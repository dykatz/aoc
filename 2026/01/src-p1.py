#!/usr/bin/env python3
import math
import sqlite3
import sys

con = sqlite3.connect(":memory:")
cur = con.cursor()

cur.execute("create table nums (val)")

for line in sys.stdin:
  val = int(line.rstrip("\n"))
  cur.execute("insert into nums values (?)", (val,))

cur.execute("select val from nums group by val order by count(*) desc limit 3")
top_three = cur.fetchall()
print("Product of top 3:", math.prod(map(lambda x: x[0], top_three)))

cur.execute("select val from nums group by val order by count(*) limit 3")
bottom_three = cur.fetchall()
print("Product of bottom 3:", math.prod(map(lambda x: x[0], bottom_three)))
