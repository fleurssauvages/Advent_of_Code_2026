#!/usr/bin/env python3
import numpy as np
import networkx as nx

##Q1, and only Q
# The full map is 19^10 cells wide, so we never build it.
# Every room only talks to the outside through 4 doors in the middle of its walls.
# So each room is summarised by a small graph with just its 4 doors N, E, S, W.
# Edge weights are shortest path lengths inside the room.
# The answer is the W door -> E door distance of T.

blocks = open("data/day12.txt", "r").read().strip().split('Room ')[1:] #Open File and split per room
recursive, mundane = {}, {}
for block in blocks:
    lines = block.strip().split('\n')
    name = lines[0][1]
    grids = '\n'.join(lines[1:]).strip().split('\n\n')
    recursive[name] = grids[0].split()
    mundane[name] = grids[1].split()

n = len(mundane['T']) #Room length
mid = n // 2 #Doors are in the middle of each wall
DOORS = ['N', 'E', 'S', 'W']
NEIGHBOURS = {'E': (0, 1, 'W'), 'S': (1, 0, 'N')} #Going out of door E you enter the W door of the room on the right, etc.

def room(graph, doors):
    roomGraph = nx.Graph()
    roomGraph.add_nodes_from(DOORS) #The nodes are the doors
    for d in DOORS:
        lengths = nx.single_source_dijkstra_path_length(graph, doors[d]) #The weight is the shortest path between each pair of doors
        for target in DOORS:
            if target != d and doors[target] in lengths:
                roomGraph.add_edge(d, target, weight=lengths[doors[target]])
    return roomGraph

def mundaneSummary(grid): #Doing the mundane
    graph = nx.Graph()
    for i in range(n):
        for j in range(n):
            if grid[i][j] == '.':
                graph.add_node((i, j)) #Graph is built on . and # tiles, we only check edges between .
                for di, dj in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                    if 0 <= i+di < n and 0 <= j+dj < n and grid[i+di][j+dj] == '.': #Neighbour is a .
                        graph.add_edge((i, j), (i+di, j+dj), weight=1) #Therefore an edge exist
    doors = {'N': (0, mid), 'E': (mid, n-1), 'S': (n-1, mid), 'W': (mid, 0)}
    for node in doors.values():
        graph.add_node(node) # We only care about the doors in the end
    return room(graph, doors) # From the full room, we output the simplified graph

def recursiveSummary(grid, summaries):
    graph = nx.Graph() #Now the recursive graph
    for i in range(n):
        for j in range(n):
            child = summaries[grid[i][j]]
            graph.add_weighted_edges_from((((i, j, a), (i, j, b), w) for a, b, w in child.edges(data='weight')))
            for door, (di, dj, other) in NEIGHBOURS.items(): #Step through a doorway costs 1
                if i+di < n and j+dj < n:
                    graph.add_edge((i, j, door), (i+di, j+dj, other), weight=1)
    doors = {'N': (0, mid, 'N'), 'E': (mid, n-1, 'E'), 'S': (n-1, mid, 'S'), 'W': (mid, 0, 'W')} 
    for node in doors.values():
        graph.add_node(node)
    return room(graph, doors)

def leftToRight(summary):
    try:
        return nx.shortest_path_length(summary, 'W', 'E', weight='weight')
    except nx.NetworkXNoPath:
        return None

summaries = {name: mundaneSummary(mundane[name]) for name in mundane} #Level 0: single mundane rooms
summaries = {name: recursiveSummary(recursive[name], summaries) for name in recursive} #Level 1: T deployed in mundane mode
for _ in range(8): #8 recursive expansions
    summaries = {name: recursiveSummary(recursive[name], summaries) for name in recursive}
print("After 8 expansions the nb of steps is:", leftToRight(summaries['T']))
