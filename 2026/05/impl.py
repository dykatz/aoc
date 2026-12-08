#!/usr/bin/env python3
import collections
import itertools
import re
import sys

num_re = re.compile(r'\d+$')
mul_re = re.compile(r'\*\d+$')
div_re = re.compile(r'/\d+$')
cnv_re = re.compile(r'\d+->\d+$')

def operation(button: str, num: int):
  if num_re.match(button):
    return num * 10 + int(button)
  elif mul_re.match(button):
    return num * int(button[1:])
  elif div_re.match(button):
    return num // int(button[1:])
  elif cnv_re.match(button):
    vals = button.split('->')
    return int(str(num).replace(vals[0], vals[1]))
  elif button == 'oct':
    return int(f'{num:o}')
  elif button == 'bksp':
    return num // 10

  return num

buttons = [x.strip('[]') for x in sys.stdin.readline().rstrip('\n').split()]
possible_outcomes = set()

for combo in itertools.product(buttons, repeat=3):
  num = 0

  for button in combo:
    num = operation(button, num)
    possible_outcomes.add(num)

print('Sum of possible outcomes for 3 presses:', sum(possible_outcomes))

all_possible_outcomes = set()
option_queue = collections.deque()
option_queue.append(0)

while option_queue:
  option = option_queue.popleft()

  if option in all_possible_outcomes:
    continue

  all_possible_outcomes.add(option)

  for button in buttons:
    new_option = operation(button, option)

    if new_option < 10000:
      option_queue.append(new_option)

print('Sum of possible outcomes:', sum(all_possible_outcomes))
