#!/usr/bin/env python3
import sqlite3
import sys

con = sqlite3.connect(':memory:')
cur = con.cursor()
cur.execute('create table tree (x number, y number, primary key (x, y))')
row = 0

for raw_line in sys.stdin:
  line = raw_line.rstrip('\n')

  for col in range(len(line)):
    if line[col] == '#':
      cur.execute('insert into tree values (?, ?)', (col, row))

  row += 1

cur.execute('select count(*) from tree a join tree b on a.x=b.x and a.y<b.y join tree c on a.y=c.y and a.x<c.x join tree d on b.y=d.y and c.x=d.x where d.y-a.y=d.x-a.x')
total_squares = cur.fetchone()
print('Total squares:', total_squares[0])

cur.execute('select count(*)/2 from tree a join tree b on (a.x,a.y)<(b.x,b.y) join tree c on c.x=a.x+a.y-b.y and c.y=a.y+b.x-a.x join tree d on d.x=b.x+a.y-b.y and d.y=b.y+b.x-a.x')
total_rotated_squares = cur.fetchone()
print('Total rotated squares:', total_rotated_squares[0])
