#!/usr/bin/env python3
import numpy as np
from collections import defaultdict

##Q1
f = open("data/day3.txt", "r") #Open File
poles = defaultdict(list) #Create empty dictionary
squares = 0
data = f.readlines() #Separate in lines

for i, line in enumerate(data): #Iterate through lines
    indexes = [j for j, ltr in enumerate(line) if ltr == '#'] #Find all '#' in line
    for j in indexes: #Iterate through indexes
        poles[i].append(j) #Add index to set
f.close() #Close File

for i in poles: #Iterate through dictionary
    for j in poles[i]: #Iterate through list
        possible_length = np.array(poles[i]) - j #Calculate possible lengths
        for possible in possible_length: #Iterate through possible lengths
            if possible > 0: #If possible length is positive
                if (i + possible) in poles and j in poles[i + possible] and (j + possible) in poles[i + possible]: #If possible length is in dictionary and index is in list
                     squares += 1 #Add 1 to squares
print("The number of squares is: ", squares) #Print the number of squares

##Q2
f = open("data/day3.txt", "r") #Open File
poles = set() #Create empty dictionary
squares = set() #Create empty set
data = f.readlines() #Separate in lines

for i, line in enumerate(data): #Iterate through lines
    indexes = [j for j, ltr in enumerate(line) if ltr == '#'] #Find all '#' in line
    for j in indexes: #Iterate through indexes
        poles.add((i, j)) #Add index to set
f.close() #Close File

for i, j in poles:
    for m, n in poles:
        if (i, j) == (m, n): #If the two points are the same
            continue #Skip
        dx, dy = m - i, n - j #Calculate the difference in x and y
        p3, p4 = (i + dy, j - dx), (m + dy, n - dx) #Calculate the other two points of the square
        if p3 in poles and p4 in poles: #If the other two points are in the list
            squares.add(tuple(sorted([(i, j), (m, n), p3, p4]))) #Add the square to the set

        p3, p4 = (i - dy, j + dx), (m - dy, n + dx) #Calculate the other two points of the square
        if p3 in poles and p4 in poles: #If the other two points are in the list
            squares.add(tuple(sorted([(i, j), (m, n), p3, p4]))) #Add the square to the set

print("The number of squares is: ", len(squares)) #Print the number of squares