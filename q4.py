# Write a program to read a text file line by line and count: 
# • The total number of lines. 
# • The total number of words. 
# • The total number of characters. 
# Print these counts as the output. 
# Input: 
# Python is great.   
# It makes coding simple. 
# Output: 
# Number of lines: 2   
# Number of words: 6   
# Number of characters: 38 

import os
import struct
path='C:/Users/ANUP KUMAR OJHA/OneDrive/Documents/assgn_5_folder/q4.txt'
with open(path,'w') as f:
    f.write('Python is great.\nIt makes coding simple. ')
with open(path,'r') as f:
    lines=f.readlines()
    print('Number of lines= ',len(lines))
    f.seek(0)
    words=f.read().split()
    print('Number of words= ',len(words))
    f.seek(0)
    characters=f.read()
    print('Number of characters= ',len(characters))