#!/usr/bin/env python3
import numpy as np

##Q1
instructions = open("data/day8.txt", "r").read().strip().split() #Open File and read path
seed = instructions[1]
start = int(instructions[4]) - 1 #Remove 1
length = int(instructions[-1])

password = seed
n = 1
while len(password) < start + length:
    password = password + password[n-1:n+n-1][::-1]
    n += 1

print("The password is", password[start:start+length])

##Q2
start = start + 100000000000000
password = seed

def char_at(i, seed): #Inverse recursion formula from gaussian n(n+1)/2
    while i >= len(seed):
        k = i - len(seed)
        n = (1 + np.sqrt(1 + 8 * k)) // 2   
        j = k - n * (n - 1) // 2          
        i = 2 * n - 2 - j 
    return seed[int(i)]

password = "".join(char_at(i, seed) for i in range(start, start + length))
print("The password is", password)
