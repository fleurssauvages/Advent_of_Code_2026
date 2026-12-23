#!/usr/bin/env python3
import numpy as np
from collections import deque, defaultdict

##Q1
f = open("data/day7.txt", "r") #Open File
instructions = [] #Create empty list
for line in f.readlines(): #Separate in lines
    instructions.append(line.strip()) #Add line to list
f.close() #Close File

order = deque() #Get the instructions
positions = defaultdict(str)
for inst in instructions:
    if "at" in inst:
        inst = inst.replace(",", " ").split()
        positions[inst[0]] = (int(inst[-2]), int(inst[-1]))
    elif "from" in inst:
        inst = inst.replace(",", " ").split()
        order.append((inst[0], inst[-1], int(inst[-4]), int(inst[-3])))
    elif "between" in inst:
        inst = inst.split()
        order.append((inst[0], inst[-3], inst[-1]))        

stagnation = 0 
while len(order) > 0:
    inst = order.pop()
    if len(inst) == 4: #This is a from
        if inst[1] in positions:
            positions[inst[0]] = (positions[inst[1]][0] + inst[2], positions[inst[1]][1] + inst[3])
            stagnation = 0
        else:
            order.appendleft(inst) #If we stagnate for more than the number of remaining instructions, lets stop
            stagnation += 1
            if stagnation == len(order):
                break
    if len(inst) == 3: #This is a between
        if inst[1] in positions and inst[2] in positions:
            positions[inst[0]] = ((positions[inst[1]][0] + positions[inst[2]][0])//2, (positions[inst[1]][1]+positions[inst[2]][1])//2)
            stagnation = 0
        else:
            order.appendleft(inst)
            stagnation += 1
            if stagnation == len(order):
                break
print("SHOVEL position is ", positions["SHOVEL"])

##Q2
# There are duplicates in the instructions files, and many names are never defined, so we actually can't resolve one name at a time.
# We need to solve AX = B, linear system of equations
names = {}
def idx(n): #We assign each name to a row
    return names.setdefault(n, len(names))

equations, values = [], []
for inst in instructions:
    w = inst.replace(",", " ").split()
    equation = defaultdict(int)
    equation[idx(w[0])] += 1
    if "at" in inst:
        values.append((int(w[-2]), int(w[-1]))) #at directly gives X = val
    elif "from" in inst: #from is Y - X = d
        equation[idx(w[-1])] -= 1
        values.append((int(w[-4]), int(w[-3])))
    elif "between" in inst: #between is 2Z - X - Y = 0
        equation[idx(w[0])] += 1
        equation[idx(w[-3])] -= 1
        equation[idx(w[-1])] -= 1
        values.append((0, 0))
    equations.append(equation)

A = np.zeros((len(equations), len(names)))
for i, row in enumerate(equations):
    for j, v in row.items():
        A[i, j] = v
B = np.array(values, dtype=float)
sol, _, rank, _ = np.linalg.lstsq(A, B, rcond=None) #We solve AX = B

position = sol[names["X"]] #And we can get back the correct value using the names table
print("X position is ", int(position[0]),",", int(position[1]))

