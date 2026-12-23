#!/usr/bin/env python3
import numpy as np

##Q1
f = open("data/day4.txt", "r") #Open File
barcodes = [] #Create empty list
for line in f.readlines(): #Separate in lines
    barcodes.append(line.strip()) #Add line to list
f.close() #Close File

instructions = 0
for code in barcodes:
    code = code
    N = 1
    Nvalid = False
    while not Nvalid:
        Nvalid = True
        for i in range(N):
            subcode = set(code[i::N])
            if '?' in subcode:
                subcode.remove('?')
            if len(subcode) > 1:
                N += 1
                Nvalid = False
                break
    instructions += N
print("The number of instructions is: ", instructions) #Print the number of instructions

##Q2
bigcode = ''.join(barcodes)
N = 1
Nvalid = False
while not Nvalid:
    Nvalid = True
    for i in range(N):
        subcode = set(bigcode[i::N])
        if '?' in subcode:
            subcode.remove('?')
        if len(subcode) > 1:
            N += 1
            Nvalid = False
            break
print("The number of instructions is: ", N) #Print the number of instructions
    