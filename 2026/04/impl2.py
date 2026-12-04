#!/usr/bin/env python3
import sys

total_barcode = ''

for raw_line in sys.stdin:
  line = raw_line.rstrip('\n')
  total_barcode += line

line_ins = 1

while line_ins < len(total_barcode):
  dummy = '?' * line_ins
  line_ins_succeeded = True

  for i in range(0, len(total_barcode), line_ins):
    subline = total_barcode[i:i+line_ins]
      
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

print('Total instructions:', line_ins)
