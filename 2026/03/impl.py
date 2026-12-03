#!/usr/bin/env python3
import itertools
import sys

row = 0
rows = []
points = set()

for line in sys.stdin:
  l = line.rstrip('\n')
  trees = [i for i in range(len(l)) if l[i] == '#']
  pairs = set(itertools.combinations(trees, 2))
  rows.append(pairs)

  for col in trees:
    points.add((row, col))
  row += 1

sum = 0

for (i, j) in itertools.combinations(range(len(rows)), 2):
  dist = j - i
  rects = rows[i] & rows[j]
  squares = list(filter(lambda x: x[1] - x[0] == dist, rects))
  sum += len(squares)

print('Total squares:', sum)

rotated_squares = set()

for ((r1, c1), (r2, c2)) in itertools.combinations(points, 2):
  dr = r2 - r1
  dc = c2 - c1

  p3 = (r1 - dc, c1 + dr)
  p4 = (r2 - dc, c2 + dr)

  if p3 in points and p4 in points:
    square = frozenset([(r1, c1), (r2, c2), p3, p4])
    rotated_squares.add(square)

print('Total rotated squares:', len(rotated_squares))
