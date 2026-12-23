#!/usr/bin/env python3
import itertools
import numpy as np
import networkx as nx

##Q1
f = open("data/day6.txt", "r") #Open File
graph = nx.Graph() #Create empty graph
for line in f.readlines(): #Separate in lines
    line = line.replace("-", ",").replace("\n", "") #Replace '-' with ',' and remove newline
    nodes = line.split(",")
    for node in nodes[1:]:
        graph.add_edge(nodes[0], node)
        graph.add_edge(node, nodes[0])
f.close() #Close File

center = nx.center(graph) #Find center of graph
print("The center of the graph is: ", center) #Print the center

##Q2
corners = nx.periphery(graph) #Find corners of graph
order = np.argsort([nx.shortest_path_length(graph, corners[0], c) for c in corners], kind="stable") #Order corners by distance from first corner
corners = [corners[i] for i in order]                          # [c0, adjA, adjB, opposite]
side = nx.shortest_path_length(graph, corners[0], corners[1])

def graph_coords(node):  # position inside the grid's own frame, with c0 at (0,0)
    d0 = nx.shortest_path_length(graph, corners[0], node)
    d1 = nx.shortest_path_length(graph, corners[1], node)
    v = (d0 + d1 - side) // 2
    return np.array([d0 - v, v])

known = {'1': (47, 30), '2': (29, 59), '3': (56, 35)} # Known coordinates of nodes
local = {k: graph_coords(k) for k in known} # Compute local coordinates of known nodes from c0
cornerLocal = [np.array(p) for p in [(0, 0), (side, 0), (0, side), (side, side)]] # Compute local coordinates of corners from c0

for perm in itertools.permutations([0, 1]):                    # try all 8 rotations/reflections
    for signs in itertools.product([1, -1], repeat=2):
        R = np.zeros((2, 2), int)
        R[0, perm[0]], R[1, perm[1]] = signs
        origin = np.array(known['1']) - R @ local['1']
        if all((origin + R @ local[k] == known[k]).all() for k in known): # Correct rotation
            cornersFrame = [tuple(int(x) for x in origin + R @ p) for p in cornerLocal]
            print("The corners of the graph are:", cornersFrame, "with IDs:", corners)
            break

desiredID = '2026'
distanceFromCorners = [(corner, nx.shortest_path_length(graph, corner, desiredID)) for corner in corners]
xmin, ymin = np.min([int(i[0]) for i in cornersFrame]), np.min([int(i[1]) for i in cornersFrame])
xmax, ymax = np.max([int(i[0]) for i in cornersFrame]), np.max([int(i[1]) for i in cornersFrame])

# Name the corners by their real position
cornerAt = {pos: corner for pos, corner in zip(cornersFrame, corners)}
dist = dict(distanceFromCorners)
dTopLeft = dist[cornerAt[(xmin, ymin)]] # (x - xmin) + (y - ymin)
dTopRight = dist[cornerAt[(xmax, ymin)]] # (xmax - x) + (y - ymin)
dBottomLeft = dist[cornerAt[(xmin, ymax)]] # (x - xmin) + (ymax - y)

x = xmin + (dTopLeft - dTopRight + (xmax - xmin)) // 2
y = ymin + (dTopLeft - dBottomLeft + (ymax - ymin)) // 2
print("The position of light", desiredID, "is:", (int(x), int(y)))