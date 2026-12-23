#!/usr/bin/env python3
import numpy as np

##Q1
instructions = open("data/day11.txt", "r").readlines() #Open File and read

def applyInstruction(number, line):
    line = line.split()
    if 'if' in line: #There is an if
        if '>' in line:
            if number <= int(line[-1]): #If the if is not verified, skip
                return number
        elif '<' in line:
            if number >= int(line[-1]):
                return number
    if '+' in line: #Else do plus or minus
        return number + int(line[4])
    if '-' in line:
        return int(line[2]) - number

def process(instructions, number):
    for line in instructions:
        number = applyInstruction(number, line)
    return number

print("Processing of 2026 gives:", process(instructions, 2026))

##Q2
# There's too many IDs that produce 2026. So we count them using intervals. 
# Each instruction is x+c or c-x, so it is a bijection, splits come from the ifs.

INF = float('inf')
def applyInstructionIntervals(intervals, line):
    line = line.split()
    result = {}
    for (lo, hi), count in intervals.items(): #We iterate over the intervals
        if 'if' not in line:
            l, h = lo, hi  #If there is no if, we don't split the interval
        elif '>' in line:
            t = int(line[-1])
            if lo <= min(hi, t):                           #If there is a if and that if is in the interval, we split
                result[(lo, min(hi, t))] = result.get((lo, min(hi, t)), 0) + count
            l, h = max(lo, t + 1), hi
        elif '<' in line: #If there is a if and that if is in the interval, we split the other way around
            t = int(line[-1])
            if max(lo, t) <= hi:
                result[(max(lo, t), hi)] = result.get((max(lo, t), hi), 0) + count
            l, h = lo, min(hi, t - 1)
        if '+' in line:
            l, h = l + int(line[4]), h + int(line[4])      #Shift the whole interval with the plus
        elif '-' in line:
            l, h = int(line[2]) - h, int(line[2]) - l      #Same for minus, but the interval is flipped
        result[(l, h)] = result.get((l, h), 0) + count
    return result

def processIntervals(instructions):
    intervals = {(-INF, INF): 1}
    for line in instructions:
        intervals = applyInstructionIntervals(intervals, line)
    return intervals

def countLocations(instructions, target):
    intervals = processIntervals(instructions)
    return sum(count for (lo, hi), count in intervals.items() if lo <= target <= hi)

print("Number of location IDs producing 2026:", countLocations(instructions, 2026))
