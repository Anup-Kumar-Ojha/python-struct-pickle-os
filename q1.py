# Write a Python program to create a text file named students.txt and store the names of 
# five students in it. After writing, open the file in read mode and display its contents on 
# the screen. Your program should ensure proper file handling (open, write, read, and 
# close). Use the with keyword for safer file operations. 
# Input:               
# ["Alice", "Bob", "Charlie", "David", "Eva"] 
# Output: 
# File 'students.txt' created successfully.   
# Contents of the file:   
# Alice   
# Bob   
# Charlie   
# David   
# Eva. 

import os
path='C:/Users/ANUP KUMAR OJHA/OneDrive/Documents/assgn_5_folder/student.txt'
with open(path,'w') as f:
    f.write('Alice\nBob\nCharlie\nDavid\nEva\n')
    print("File 'student.txt' created successfully.")
if os.path.exists(path):
    print('File in documents:')
    with open(path,'r') as f:
        content=f.read()
        print(content) 