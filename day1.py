#!/usr/bin/env python3
import numpy as np
from collections import Counter

##Q1
f = open("data/day1.txt", "r") #Open File
crates = [] #Create empty list
for line in f.readlines(): #Separate in lines
    crates.append(int(line.strip())) #Add line to list
f.close() #Close File

IDs = Counter(crates) #Count occurences of each ID
commons = IDs.most_common(3) #Get the 3 most common IDs
value = commons[0][0] * commons[1][0] * commons[2][0] #Multiply the 3 most common IDs
print("The value of the 3 most common IDs is: ", value) #Print the value

##Q2
notcommons = IDs.most_common()[:-4:-1] #Get the 3 least common IDs
value = notcommons[0][0] * notcommons[1][0] * notcommons[2][0] #Multiply the 3 least common IDs
print("The value of the 3 least common IDs is: ", value) #Print the value