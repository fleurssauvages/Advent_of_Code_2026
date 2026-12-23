#!/usr/bin/env python3
import numpy as np
from collections import deque

##Q1
map = open("data/day9.txt", "r").read().strip().split() #Open File and read
map = ['#'*(len(map[0]))] + map + ['#'*(len(map[0]))] #Surround by # for easy calculations of edges
map = np.array([list('#' + row + '#') for row in map]) #Get the map

nodes = {'|': ((-1, 0), (1, 0)), '-': ((0, -1), (0, 1)), 'F': ((1, 0), (0, 1)), '7': ((1, 0), (0, -1)), 'L': ((-1, 0), (0, 1)), 'J': ((-1, 0), (0, -1))} #Connections
shapes = {frozenset(dirs): char for char, dirs in nodes.items()} # Reverse dict, but dict can't accept tuple of tuples, so use frozenset
DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))

def around(map, i, j):
    forced, possible = set(), set() #Check forced connections or empty spaces
    for di, dj in DIRS: #Couple of neighbours
        neighbour = map[i+di][j+dj]
        if neighbour == '.': #Check empty spaces around
            possible.add((di, dj))
        elif neighbour != '#' and (-di, -dj) in nodes[neighbour]: #Check neighbours pointing at us, i.e forced connections
            forced.add((di, dj))
            possible.add((di, dj))
    return forced, possible

def loop(map, i, j): #Added for part 2, not needed for part 1
    if map[i][j] not in nodes: #This is still a free space, get out
        return 0
    di, dj = nodes[map[i][j]][0] #Check where we point at
    ci, cj, size = i+di, j+dj, 1 #We point there, loop is size 1 for now
    while (ci, cj) != (i, j): #We are not looping yet
        char = map[ci][cj] #Check where we point next
        if char not in nodes: #Reached an empty space, no loop
            return 0
        size += 1 #Otherwise, loop increase
        di, dj = nodes[char][0] if nodes[char][1] == (-di, -dj) else nodes[char][1] #Check next node
        ci, cj = ci+di, cj+dj #This is the new neighbour
    return size

def place(map, i, j, char, queue, full):
    map[i][j] = char
    # A loop can only close if both tiles we point at are also pointing at us
    if full and all(map[i+di][j+dj] in nodes for di, dj in nodes[char]):
        size = loop(map, i, j)
        if size and size != full: #A loop that does not contain every tile: dead end
            return False
    # We added information to our neighbours, if they are empty, lets recheck them by adding them into the queue
    for di, dj in DIRS:
        if map[i+di][j+dj] == '.':
            queue.append((i+di, j+dj))
    return True

def fill(map, queue, full=0):
    while queue: #There is still empty spaces
        i, j = queue.popleft() #Take a free space from the queue
        forced, possible = around(map, i, j) #Check what points at us and what is free
        if len(forced) > 2 or len(possible) < 2: #Impossible tile since there is no T-shape or dead-end shape
            return False
        # Either two forced connections poiting at us, or only two possible ones left, i.e two blockades and two free spaces/or connections, like a forced corner due to two #
        if len(forced) == 2:
            char = shapes[frozenset(forced)]
        elif len(possible) == 2:
            char = shapes[frozenset(possible)]
        else:
            continue #Otherwise we don't know, drop it until more info from our neighbour
        if not place(map, i, j, char, queue, full): 
            return False
    return True

def get_positions(map): #Get the nodes for final calculation
    positions = {char: [] for char in nodes}
    for i in range(1, map.shape[0]-1):
        for j in range(1, map.shape[1]-1):
            if map[i][j] in nodes:
                positions[map[i][j]].append((i-1, j-1))
    return positions

value = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13} #Values for each char

def get_value(positions):
    #value times 1 + nb of rows + nb of cols times 1000
    return sum(value[char] * (1 + i + 1000*j) for char, places in positions.items() for i, j in places)

fill(map, deque(zip(*np.where(map == '.')))) #Start with all the empty spaces in the queue
positions = get_positions(map)
print("The PCB value print time is:", get_value(positions))

##Q2
full = int((map != '#').sum()) #The final loop goes through every tile that is not a #, this is used to check if the final loop contains everyone

def search(map): #BFS
    if not (map == '.').any(): #Nothing left to fill: fill/place already checked it is one full loop
        return map
    best = None
    for i, j in zip(*np.where(map == '.')):
        forced, possible = around(map, i, j) # What is forced, what is possible
        options = [shapes[pair] for pair in shapes if forced <= pair <= possible] #Potential options of shapes
        if best is None or len(options) < len(best[2]): 
            best = (i, j, options)
            if len(options) <= 1:
                break
    i, j, options = best
    for char in options:
        guess = map.copy() #Each guess works on its own copy, so backtracking is just dropping it
        queue = deque() #Redo a queue
        if place(guess, i, j, char, queue, full) and fill(guess, queue, full):
            solved = search(guess) #BFS iteration
            if solved is not None:
                return solved
    return None #Every option failed: backtrack

solved = search(map.copy())
positionsSolved = get_positions(solved)
print("The full loop print time is:", get_value(positionsSolved))
