# Write a program that uses the with keyword to handle files safely. The program 
# should open a file called poem.txt, write a short poem into it, and then automatically 
# close the file without explicitly calling close(). After writing, reopen the file in read 
# mode and print the poem line by line. 
# Input: 
# L1, L2 
# Roses are red,   
# Violets are blue,   
# Python is fun,   
# And so are you. 
# Output: 
# Poem written to file successfully.   
# Reading back from poem.txt:   
# Roses are red,   
# Violets are blue,   
# Python is fun,   
# And so are you. 

import os
path='C:/Users/ANUP KUMAR OJHA/OneDrive/Documents/assgn_5_folder/poem.txt'

with open(path,'w') as f:
    f.write('''Roses are red,   
            Violets are blue,   
            Python is fun,   
            And so are you.  
            Poem written to file successfully.   
            Reading back from poem.txt:   
            Roses are red,   
            Violets are blue,   
            Python is fun,   
            And so are you. ''')
if os.path.exists(path):
    try:
        with open(path,'r')as f:
            content=f.read()
            print(content)
    except FileNotFoundError:
        print('Error: File not found.')
    except Exception as e:
        print('Error: ',e)