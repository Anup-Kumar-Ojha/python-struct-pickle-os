# Write a Python program that demonstrates the use of a file pointer (seek()). The 
# program should: 
# • Open a text file, 
# • Read the first 10 characters, 
# • Move the file pointer back to the beginning, 
# • Read and print the entire file. 
# Input: 
# Hello Python World! 
# Output: 
# First 10 characters: Hello Pyth   
# Full file contents after seek(): Hello Python World! 

import os
import struct
path='C:/Users/ANUP KUMAR OJHA/OneDrive/Documents/assgn_5_folder/q5.txt'
with open(path,'w') as f:
    f.write('Hello Python World!')
with open(path,'r') as f:
    print('Reading first 10 characters: ')
    content1=f.read(10)
    print(content1)
    print('Reading entire file:')
    f.seek(0)
    content2=f.read()
    print(content2)