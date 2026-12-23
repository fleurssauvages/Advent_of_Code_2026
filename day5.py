#!/usr/bin/env python3
import numpy as np
from collections import deque

##Q1
buttons = open("data/day5.txt", "r").read().strip().split() #Open File and read path

def instruction(number, b):
    b = b.replace('[', '').replace(']', '') #Remove brackets
    if len(number) > 0:
        if b == 'bksp':
            return number[:-1] #Return number without last digit
        if b == 'oct':
            return str(int(oct(int(number))[2:])) #Return octal representation of number
        if '->' in b:
            return number.replace(b[0], b[-1]) #Replace first digit with last digit
        if '/' in b:
            return str(int(np.floor(int(number) / int(b[-1])))) #Return floor division of number by last digit
        if '*' in b:
            return str(int(number) * int(b[-1])) #Return multiplication of number by last digit
    if len(b) == 1:
        if number == '0':
            return b #Return button pressed
        return number + b #Return number with button pressed
    return ''

def process(buttons):
    numbers = set([0]) #Create empty set
    number = '0'
    for b in buttons: #Iterate through buttons
        number = instruction(number, b) #Process button
        if len(number) > 0: #If number is not empty
            numbers.add(number) #Add number to set
    return numbers #Return visited numbers

numbers = set()
print(buttons)
for a in buttons:
    for b in buttons:
        for c in buttons:
            numbers = numbers.union(process([a, b, c])) #Process all combinations of buttons

print("The sum of different numbers is: ", np.sum([int(number) for number in numbers])) #Print the number of different numbers

##Q2
itemstoTest = deque()
for button in buttons:
    itemstoTest.append(('0', button)) #Add button to deque

numbers = set('0')
while len(itemstoTest) > 0: #While there are buttons to test
    number, button = itemstoTest.popleft() #Get first button to test
    newnumber = instruction(number, button) #Process button
    if newnumber not in numbers and len(newnumber) > 0 and len(newnumber) < 5: #If number is not already visited and is not emptyy
        numbers.add(newnumber) #Add number to set
        for button in buttons: #Iterate through buttons
            itemstoTest.append((newnumber, button)) #Add button to deque

print("The sum of different numbers is: ", np.sum([int(number) for number in numbers])) #Print the number of different numbers