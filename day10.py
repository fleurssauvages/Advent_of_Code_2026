#!/usr/bin/env python3
import numpy as np
import networkx as nx
import heapq

##Q1
map = open("data/day10.txt", "r").read().strip().split() #Open File and read
DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1)) # Motions possible
graph = nx.Graph() #Initialize the graph
shelters = []
robotstarts = []
regionsizes = []

for i, row in enumerate(map):
    sheltersperrow = 0 #All shelters are on the same row for a given region
    for j, char in enumerate(row):
        if char in '.S@': #This is tile where moving is possible
            graph.add_node((i,j)) # We add it to the graph
            if char == 'S':
                shelters.append((i,j)) # This is a start
                sheltersperrow += 1 # Add start to region
            if char == '@':
                robotstarts.append((i,j)) # This is the end
            for l, m in DIRS:
                neighbour = (i+l, j+m) # Check potential edge for the graph
                if map[neighbour[0]][neighbour[1]] in '.S@':
                    graph.add_edge((i,j),(i+l, j+m))
    if sheltersperrow != 0: # If this a row with shelters, the number of shelters per region is given here
        regionsizes.append(sheltersperrow)

pathslengths = []
for start, end in zip(shelters, robotstarts):
    path = nx.shortest_path(graph, source=start, target=end) # Find shortest path per graph
    pathslengths.append(len(path)-1) # Remove the start, as we want the number of instructions

regionpathlengths = []
for regionsize in regionsizes:
    regionpathlengths.append(np.sum(pathslengths[:regionsize])) # Compute per region
    pathslengths = pathslengths[regionsize:] # Remove the computed regions

print("The multiplication of path length is:", np.prod(regionpathlengths))

## Q2

dirToLetter = {(-1, 0): 'U', (1, 0): 'D', (0, -1): 'L', (0, 1):'R'}

def solveMultiplePaths(starts, ends):
    #A standard queue BFS stalls with a lot of robot, so we use the remaining distance as a heuristic
    dists = [nx.single_source_shortest_path_length(graph, e) for e in ends]
    def h(state):
        return max(dists[i][p] for i, p in enumerate(state))
    parent = {starts: None} #We store the state as the current position + used direction to compute the final state of instructions
    cost = {starts: 0} #Cost to explore each state
    heap = [(h(starts), 0, starts)] #Heap queue, as A* algorithm
    while heap:
        _, c, positions = heapq.heappop(heap) #We pop the closest to the goal
        if positions == ends: #We arrived, lets just return the resul
            instr = []
            while parent[positions]:
                positions, letter = parent[positions]
                instr.append(letter)
            return ''.join(reversed(instr)) #Instructions are joint previous directions
        for d, letter in dirToLetter.items(): #Apply potential instructions
            new = tuple((p[0]+d[0], p[1]+d[1]) if (p[0]+d[0], p[1]+d[1]) in graph else p for p in positions) #If we can move, we move, otherwise that mean we bump in a wall and don't move
            if c + 1 < cost.get(new, float('inf')): #If it cost less that a previous state, lets skip
                cost[new] = c + 1 #New cost
                parent[new] = (positions, letter) #What we did
                heapq.heappush(heap, (c + 1 + h(new), c + 1, new)) #Add it to the queue

instructionsPerRegion = []
for regionsize in regionsizes:
    starts = tuple(robotstarts[:regionsize])
    ends = tuple(shelters[:regionsize])
    robotstarts = robotstarts[regionsize:]
    shelters = shelters[regionsize:]
    instructions = solveMultiplePaths(starts, ends)
    instructionsPerRegion.append(len(instructions))

print("The multiplication of broadcasted paths:", np.prod(instructionsPerRegion))