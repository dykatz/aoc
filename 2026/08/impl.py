#!/usr/bin/env python3
import math
import sys

results = {}

for raw_line in sys.stdin:
  line = raw_line.rstrip('\n').split(':')
  results[line[0]] = line[1].strip()

seed = results['Seed'].encode('utf-8')
password_start = int(results['Password start'])
password_length = int(results['Password length'])

def block_for(index: int) -> int:
  return (math.isqrt(8 * index + 1) + 1) // 2

def calculate(seed: bytes, offset: int, length: int) -> str:
  result = bytearray()
  pos = offset - 1
  end = pos + length
  seed_len = len(seed)
  seed_stop = min(seed_len, end)

  if pos < seed_stop:
    result += memoryview(seed)[pos:seed_stop]
    pos = seed_stop

  if pos == end:
    return result.decode('utf-8')

  last = block_for(end - 1 - seed_len)
  needed = 2 * last - 1
  prefix = bytearray(seed[:needed])
  block = 1

  while len(prefix) < needed:
    source_end = 2 * block - 1
    count = min(block, needed - len(prefix))
    prefix.extend(prefix[source_end - count : source_end][::-1])
    block += 1

  block = block_for(pos - seed_len)
  start = seed_len + (block - 1) * block // 2

  while pos < end:
    skip = pos - start
    count = min(block - skip, end - pos)
    source_end = 2 * block - 1 - skip
    result += prefix[source_end - count : source_end][::-1]
    pos += count
    start += block
    block += 1

  return result.decode('utf-8')

print('Password for part 1:', calculate(seed, password_start, password_length))

password_start = 100000000000000 + password_start
print('Password for part 2:', calculate(seed, password_start, password_length))
