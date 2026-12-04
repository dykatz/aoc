#!/usr/bin/env python3
import sys

sum = 0

for raw_line in sys.stdin:
  line = raw_line.rstrip('\n')

  line_ins = 1

  while line_ins < len(line):
    dummy = '?' * line_ins
    line_ins_succeeded = True

    for i in range(0, len(line), line_ins):
      subline = line[i:i+line_ins]
      
      for j in range(len(subline)):
        if subline[j] == '?':
          continue
      
        if dummy[j] == '?':
          dummy = dummy[:j] + subline[j] + dummy[j + 1:]
          continue
          
        if subline[j] != dummy[j]:
          line_ins_succeeded = False
          break

      if not line_ins_succeeded:
        break

    if line_ins_succeeded:
      break
    
    line_ins += 1

  sum += line_ins

print('Total instructions:', sum)
