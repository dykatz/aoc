#!/usr/bin/env python3
import sys

import z3

board = {}
width = 0
height = 0
cost = 0
complete_cost = 0
dirty = True

costs = {
  '|': 2,
  '-': 3,
  'F': 5,
  '7': 7,
  'L': 11,
  'J': 13
}

left_allowed = frozenset(['-', 'F', 'L'])
right_allowed = frozenset(['-', '7', 'J'])
top_allowed = frozenset(['|', 'F', '7'])
bottom_allowed = frozenset(['|', 'L', 'J'])

top_bottom = frozenset([top_allowed, bottom_allowed])
top_left = frozenset([top_allowed, left_allowed])
top_right = frozenset([top_allowed, right_allowed])
left_right = frozenset([left_allowed, right_allowed])
bottom_left = frozenset([bottom_allowed, left_allowed])
bottom_right = frozenset([bottom_allowed, right_allowed])

symbols = {
  top_bottom: '|',
  top_left: 'J',
  top_right: 'L',
  left_right: '-',
  bottom_left: '7',
  bottom_right: 'F'
}

for row, raw_line in enumerate(sys.stdin):
  line = raw_line.rstrip('\n')
  width = len(line)
  height = row + 1

  for col, char in enumerate(line):
    if char != '.':
      board[(col, row)] = char

def neighbors(x: int, y: int):
  yield (x - 1, y, left_allowed)
  yield (x + 1, y, right_allowed)
  yield (x, y - 1, top_allowed)
  yield (x, y + 1, bottom_allowed)

def is_cell_open(x: int, y: int, allowed: frozenset[str]):
  if x < 0 or x >= width: return 'false'
  if y < 0 or y >= height: return 'false'
  if (x, y) not in board: return 'open'
  return 'required' if board[(x, y)] in allowed else 'false'

while dirty:
  dirty = False

  for x in range(width):
    for y in range(height):
      if (x, y) in board:
        continue

      open_cells = set()
      required_cells = set()

      for (n_x, n_y, n_allowed) in neighbors(x, y):
        neighbor_status = is_cell_open(n_x, n_y, n_allowed)
        if neighbor_status != 'false': open_cells.add(n_allowed)
        if neighbor_status == 'required': required_cells.add(n_allowed)

      if len(required_cells) == 2:
        board[(x, y)] = symbols[frozenset(required_cells)]
        dirty = True
      elif len(open_cells) == 2:
        board[(x, y)] = symbols[frozenset(open_cells)]
        dirty = True

for ((col, row), char) in board.items():
  if char in costs:
    cost += costs[char] * (1 + row + col * 1000)

print('Cost:', cost)

s = z3.SolverFor("QF_FD")

opposite = {
  left_allowed: right_allowed,
  right_allowed: left_allowed,
  top_allowed: bottom_allowed,
  bottom_allowed: top_allowed,
}
pipe_directions = {symbol: directions for directions, symbol in symbols.items()}

incident = {
  (x, y): {}
  for y in range(height)
  for x in range(width)
  if board.get((x, y)) != '#'
}

if not incident:
  print('Failed: no cells to form a loop')
  sys.exit(1)

for x, y in incident:
  for nx, ny, direction in neighbors(x, y):
    if (nx, ny) not in incident or (nx, ny) <= (x, y):
      continue

    link = z3.Bool(f'link_{x}_{y}_to_{nx}_{ny}')
    incident[(x, y)][direction] = ((nx, ny), link)
    incident[(nx, ny)][opposite[direction]] = ((x, y), link)

for cell, edges in incident.items():
  terms = [(link, 1) for _, link in edges.values()]
  s.add(z3.PbEq(terms, 2) if len(terms) >= 2 else z3.BoolVal(False))

  symbol = board.get(cell)
  if symbol is not None:
    directions = pipe_directions[symbol]
    for direction, (_, link) in edges.items():
      s.add(link == (direction in directions))

root = next(iter(incident))

while True:
  result = s.check()
  if result != z3.sat:
    print('Failed:', result)
    sys.exit(1)

  model = s.model()
  selected = {
    cell: {
      direction: neighbor
      for direction, (neighbor, link) in edges.items()
      if z3.is_true(model.eval(link, model_completion=True))
    }
    for cell, edges in incident.items()
  }

  remaining = set(incident)
  components = []

  while remaining:
    start = remaining.pop()
    component = {start}
    pending = [start]

    while pending:
      for neighbor in selected[pending.pop()].values():
        if neighbor in remaining:
          remaining.remove(neighbor)
          component.add(neighbor)
          pending.append(neighbor)

    components.append(component)

  if len(components) == 1:
      break

  for component in components:
    boundary = [
      (link, 1)
      for cell in component
      for neighbor, link in incident[cell].values()
      if neighbor not in component
    ]

    if len(boundary) < 2:
      print('Failed: unsat')
      sys.exit(1)

    s.add(z3.PbGe(boundary, 2))

for cell, directions in selected.items():
  if cell not in board:
    board[cell] = symbols[frozenset(directions)]

complete_cost = sum(
  costs[char] * (1 + row + col * 1000)
  for (col, row), char in board.items()
  if char in costs
)

print('Complete cost:', complete_cost)
