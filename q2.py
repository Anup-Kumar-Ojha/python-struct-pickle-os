# Write a Python program to demonstrate file exception handling. The program should 
# attempt to open a file named data.txt. If the file does not exist, display an error 
# message like “Error: File not found.” instead of crashing. If the file exists, print its 
# contents. 
# Input: 
# Case 1: data.txt does not exist 
# Case 2: data.txt contains → 
# Python is powerful. 
# Output: 
# Case 1: 
# Error: File not found. 
# Case 2: 
# File opened successfully.   
# Contents of data.txt:   
# Python is powerful. 

import os
path='C:/Users/ANUP KUMAR OJHA/OneDrive/Documents/assgn_5_folder/data.txt'
with open(path,'w') as f:
    f.write('Python is powerful.')
if os.path.exists(path):
    try:
        with open(path,'r')as f:
            content=f.read()
            print(content)
    except FileNotFoundError:
        print('Error: File not found.')
    except Exception as e:
        print('Error: ',e)