#!/usr/bin/env python3
import sys

results = {}

for raw_line in sys.stdin:
  line = raw_line.rstrip('\n').split(':')
  results[line[0]] = line[1].strip()

seed = results['Seed']
password_start = int(results['Password start'])
password_length = int(results['Password length'])

noise = seed
iteration = 0

while len(noise) < password_length + password_start:
  noise += noise[iteration:1+2*iteration][::-1]
  iteration += 1

print('Password for part 1:', noise[password_start-1:password_start+password_length-1])
