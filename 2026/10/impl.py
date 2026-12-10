#!/usr/bin/env python3
import collections
import heapq
import sys


def dijkstra(graph: dict[tuple[int, int], set[tuple[int, int]]], start: tuple[int, int]):
  distances = {node: float('inf') for node in graph}
  distances[start] = 0
  previous_nodes: dict[tuple[int, int], tuple[int, int] | None] = {node: None for node in graph}
  priority_queue = [(0, start)]

  while priority_queue:
    current_distance, current_node = heapq.heappop(priority_queue)

    if current_distance > distances[current_node]:
      continue

    for neighbor in graph[current_node]:
      distance = current_distance + 1

      if distance < distances[neighbor]:
        distances[neighbor] = distance
        previous_nodes[neighbor] = current_node
        heapq.heappush(priority_queue, (distance, neighbor))

  return distances, previous_nodes

def get_shortest_path(previous_nodes, target):
  path = []
  current = target

  while current is not None:
    path.append(current)
    current = previous_nodes[current]

  return path[::-1]

class Map:
  robots: set[tuple[int, int]]
  shelters: set[tuple[int, int]]
  paths: set[tuple[int, int]]

  def __init__(self):
    self.robots = set()
    self.shelters = set()
    self.paths = set()

maps: list[Map] = [Map()]
start_of_block = 0

for raw_row, raw_line in enumerate(sys.stdin):
  line = raw_line.rstrip('\n')

  if line == '':
    maps.append(Map())
    start_of_block = raw_row + 1
    continue

  map = maps[-1]
  row = raw_row - start_of_block

  for col, char in enumerate(line):
    if char == '.':
      map.paths.add((col, row))
    elif char == '@':
      map.robots.add((col, row))
    elif char == 'S':
      map.shelters.add((col, row))

product = 1

for map in maps:
  open_spaces = map.robots | map.shelters | map.paths
  graph: dict[tuple[int, int], set[tuple[int, int]]] = collections.defaultdict(set)
  shortest_paths = {}
  sum = 0

  for (x1, y1) in open_spaces:
    for (x2, y2) in ((x1 - 1, y1), (x1 + 1, y1), (x1, y1 - 1), (x1, y1 + 1)):
      if (x2, y2) in open_spaces:
        graph[(x1, y1)].add((x2, y2))

  for robot in map.robots:
    distances, previous = dijkstra(graph, robot)

    for shelter in map.shelters:
      shortest_paths[(robot, shelter)] = distances[shelter]

  shortest_paths_by_len = sorted([(distance, pair) for pair, distance in shortest_paths.items()])

  while len(shortest_paths_by_len) > 0:
    (shortest_len, (robot, shelter)) = shortest_paths_by_len.pop(0)
    sum += shortest_len
    shortest_paths_by_len = [(path_len, (path_robot, path_shelter)) for (path_len, (path_robot, path_shelter)) in shortest_paths_by_len if path_robot != robot and path_shelter != shelter]

  product *= sum

print('Product:', product)
