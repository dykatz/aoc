#!/usr/bin/env python3
import re
import sys

import z3

absolute_pattern = re.compile(r'([A-Z]+) is at (\d+),(\d+)$')
relative_pattern = re.compile(r'([A-Z]+) is ([+\-]\d+),([+\-]\d+) from ([A-Z]+)$')
between_pattern = re.compile(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$')

absolute_positions = []
relative_positions = []
between_positions = []

for raw_line in sys.stdin:
  line = raw_line.rstrip('\n')
  absolute_match = absolute_pattern.match(line)

  if absolute_match:
    variable = absolute_match.group(1)
    x = int(absolute_match.group(2))
    y = int(absolute_match.group(3))
    absolute_positions.append((variable, x, y))
  else:
    relative_match = relative_pattern.match(line)

    if relative_match:
      variable = relative_match.group(1)
      dx = int(relative_match.group(2))
      dy = int(relative_match.group(3))
      parent = relative_match.group(4)
      relative_positions.append((variable, parent, dx, dy))
    else:
      between_match = between_pattern.match(line)

      if between_match:
        variable = between_match.group(1)
        parent_1 = between_match.group(2)
        parent_2 = between_match.group(3)
        between_positions.append((variable, parent_1, parent_2))

s = z3.Solver()

class VariableDict(dict):
  def __missing__(self, key):
    val = (z3.Real(f'x_{key}'), z3.Real(f'y_{key}'))
    self[key] = val
    return val

variables = VariableDict()

for (variable, x, y) in absolute_positions:
  (vx, vy) = variables[variable]
  s.add(vx == x)
  s.add(vy == y)

for (variable, parent, dx, dy) in relative_positions:
  (var_x, var_y) = variables[variable]
  (par_x, par_y) = variables[parent]
  s.add(var_x == par_x + dx)
  s.add(var_y == par_y + dy)

for (variable, parent_1, parent_2) in between_positions:
  (var_x, var_y) = variables[variable]
  (p1_x, p1_y) = variables[parent_1]
  (p2_x, p2_y) = variables[parent_2]
  s.add(2 * var_x == p1_x + p2_x)
  s.add(2 * var_y == p1_y + p2_y)

result = s.check()
if result != z3.sat:
  print('Program could not complete:', result)
  sys.exit(1)

m = s.model()
coordinates = {variable: (m[x], m[y]) for (variable, (x, y)) in variables.items()}

(shovel_x, shovel_y) = coordinates['SHOVEL']
print('SHOVEL x=', shovel_x, 'y=', shovel_y)

(x_x, x_y) = coordinates['X']
print('X x=', x_x, 'y=', x_y)
