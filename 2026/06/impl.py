#!/usr/bin/env python3
import collections
import sqlite3
import sys

anchors = {
  1: (47, 30),
  2: (29, 59),
  3: (56, 35)
}

con = sqlite3.connect(':memory:')
cur = con.cursor()
cur.execute('create table connections (l1 number, l2 number, primary key (l1, l2))')

for raw_line in sys.stdin:
  line = raw_line.rstrip('\n')
  split_1 = line.split('-')
  split_2 = split_1[1].split(',')
  light_id = int(split_1[0])

  for connection_id in map(int, split_2):
    cur.execute('insert into connections values (?, ?), (?, ?)', (light_id, connection_id, connection_id, light_id))

cur.execute('create table temp_c as select * from connections')

while True:
  cur.execute('select count(*) from (select l1 from temp_c group by l1 having count(*) > 3)')
  count = cur.fetchone()[0]

  if count < 2:
    break

  cur.execute('delete from temp_c where l2 in (select l1 from temp_c group by l1 having count(*) < 4)')

cur.execute('select l1 from temp_c group by l1 having count(*) > 3')
print('Center light id:', cur.fetchone()[0])
cur.execute('drop table temp_c')

cur.execute('select l1 from connections group by l1 having count(*) = 2')
corners = [i[0] for i in cur.fetchall()]

def search(id):
  search_queue = collections.deque()
  search_queue.append(id)

  item_costs = { id: 0 }

  while search_queue:
    old_item = search_queue.popleft()
    old_item_cost = item_costs[old_item]
    cur.execute('select l2 from connections where l1=?', (old_item,))
    new_items = cur.fetchall()

    for new_item in new_items:
      item_id = new_item[0]

      if item_id not in item_costs or item_costs[item_id] > old_item_cost + 1:
        item_costs[item_id] = old_item_cost + 1
        search_queue.append(item_id)

  return item_costs

corners_costs = [(corner, search(corner)) for corner in corners]
diff_x = anchors[2][0] - anchors[1][0]
diff_y = anchors[2][1] - anchors[1][1]
absolute_corners = {}

for (corner, corner_costs) in corners_costs:
  cost_difference = corner_costs[2] - corner_costs[1]
  if cost_difference == diff_x + diff_y:
    absolute_corners['tl'] = corner_costs
  elif cost_difference == diff_y - diff_x:
    absolute_corners['tr'] = corner_costs
  elif cost_difference == diff_x - diff_y:
    absolute_corners['bl'] = corner_costs
  elif cost_difference == -diff_x - diff_y:
    absolute_corners['br'] = corner_costs

def relative_position(p):
  return (absolute_corners['tl'][p] - absolute_corners['tr'][p], absolute_corners['tl'][p] - absolute_corners['bl'][p])

def position(p):
  (rel_x, rel_y) = relative_position(p)
  (rel_x_1, rel_y_1) = relative_position(1)
  (x_1, y_1) = anchors[1]
  return (x_1 + ((rel_x - rel_x_1) // 2), y_1 + ((rel_y - rel_y_1) // 2))

print('Position of 2026:', position(2026))
