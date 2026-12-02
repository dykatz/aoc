#!/usr/bin/env python3
import collections
import sys

gaps = {
    'rr': 6,
    'ro': 1,
    'ry': 2,
    'rg': 3,
    'rb': 4,
    'rv': 5,
    'oo': 6,
    'oy': 1,
    'og': 2,
    'ob': 3,
    'ov': 4,
    'or': 5,
    'yy': 6,
    'yg': 1,
    'yb': 2,
    'yv': 3,
    'yr': 4,
    'yo': 5,
    'gg': 6,
    'gb': 1,
    'gv': 2,
    'gr': 3,
    'go': 4,
    'gy': 5,
    'bb': 6,
    'bv': 1,
    'br': 2,
    'bo': 3,
    'by': 4,
    'bg': 5,
    'vv': 6,
    'vr': 1,
    'vo': 2,
    'vy': 3,
    'vg': 4,
    'vb': 5
}

line = sys.stdin.readline().rstrip("\n")
sum = gaps['r' + line[0]]

for i in range(1, len(line)):
  sum += gaps[line[i-1:i+1]]

print('Total distance:', sum)

line_counter = collections.Counter(line)
psum = line_counter['r'] * 6
last_color = 'r'

for c in 'vbgyo':
  if line_counter[c] > 0:
    psum += (line_counter[c] - 1) * 6
    psum += gaps[last_color + c]
    last_color = c

print('Total possible distance:', psum)
