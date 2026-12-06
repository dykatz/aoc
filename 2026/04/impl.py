#!/usr/bin/env python3
import sys

def get_line_ins(line):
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

  return line_ins

sum = 0
total_barcode = ''

for raw_line in sys.stdin:
  line = raw_line.rstrip('\n')
  line_ins = get_line_ins(line)
  sum += line_ins
  total_barcode += line

total_line_ins = get_line_ins(total_barcode)

print('Total instructions for all lines:', sum)
print('Total instructions for one big line:', total_line_ins)
