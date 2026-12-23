#!/usr/bin/env python3
import numpy as np
from collections import Counter

##Q1
waypoints = dict({'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}) #Create dictionary of waypoints
path = open("data/day2.txt", "r").read().strip() #Open File and read path
position = 0
length = 0
for goto in path: #Iterate through path
    nextpos = waypoints[goto] - position #Calculate next position
    if nextpos <= 0: #If next position is negative
        nextpos += 6 #Add 6 to next position
    position = waypoints[goto] #Update position
    length += nextpos #Add next position to length
print("The length of the path is: ", length) #Print the length

##Q2
path = Counter(path) #Count occurences of each waypoint
length = (path['r'] + path['v'] + path['b'] + path['g'] + path['y'] + path['o'])*6 - 5
print("The length of the path is: ", length) #Print the length