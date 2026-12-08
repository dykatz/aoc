#!/usr/bin/env python3
import subprocess
import sys

results = {}

for raw_line in sys.stdin:
  line = raw_line.rstrip('\n').split(':')
  results[line[0]] = line[1].strip()

seed = results['Seed']
password_start = results['Password start']
password_length = results['Password length']

p1 = subprocess.run(['./impl', '-s', seed, '-o', password_start, '-l', password_length], capture_output=True, text=True, check=True)
print('Password for part 1:', p1.stdout)

password_start = str(100000000000000 + int(password_start))
p2 = subprocess.run(['./impl', '-s', seed, '-o', password_start, '-l', password_length], capture_output=True, text=True, check=True)
print('Password for part 2:', p2.stdout)
