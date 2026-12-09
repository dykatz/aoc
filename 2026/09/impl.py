#!/usr/bin/env python3
import collections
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

s = z3.Solver()
links = collections.defaultdict(list)

for x1 in range(width - 1):
  x2 = x1 + 1

  for y in range(height):
    x_link = z3.Int(f'link_{x1}_{y}_to_{x2}_{y}')

    links[(x1, y)].append(x_link)
    links[(x2, y)].append(x_link)

    point_0 = board.get((x1, y), None)
    point_x = board.get((x2, y), None)

    if point_0 is None and point_x is None:
      s.add(x_link >= 0)
      s.add(x_link <= 1)
    elif point_0 in left_allowed or point_x in right_allowed:
      s.add(x_link == 1)
    else:
      s.add(x_link == 0)

for x in range(width):
  for y1 in range(height - 1):
    y2 = y1 + 1

    y_link = z3.Int(f'link_{x}_{y1}_to_{x}_{y2}')

    links[(x, y1)].append(y_link)
    links[(x, y2)].append(y_link)

    point_0 = board.get((x, y1), None)
    point_y = board.get((x, y2), None)

    if point_0 is None and point_y is None:
      s.add(y_link >= 0)
      s.add(y_link <= 1)
    elif point_0 in top_allowed or point_y in bottom_allowed:
      s.add(y_link == 1)
    else:
      s.add(y_link == 0)

for ((x, y), coord_links) in links.items():
  vector = z3.IntVector(f'v_{x}_{y}', len(coord_links))
  if board.get((x, y), None) == '#':
    s.add(z3.Sum(vector) == 0)
  else:
    s.add(z3.Sum(vector) == 2)

  for (i, item) in enumerate(vector):
    s.add(item == coord_links[i])

result = s.check()

if result != z3.sat:
  print('Failed:', result)
  sys.exit(1)

# TODO

for ((col, row), char) in board.items():
  if char in costs:
    complete_cost += costs[char] * (1 + row + col * 1000)

print('Complete cost:', complete_cost)
