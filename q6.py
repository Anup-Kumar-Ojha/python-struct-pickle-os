# (a) Write a Python code that asks the user to enter a diary note and then attempts to 
# create a text file named "diary.txt". Before writing, the program must check 
# whether the file already exists; if it does, display a message informing the user that 
# the file already exists and avoid overwriting any previous content. If the file does 
# not exist, the program should create it and write the current date followed by the 
# user's diary entry. 
# (b) In a second part, write another Python code that attempts to open and read the 
# contents of "diary.txt", displaying its full content on the screen; if the file is 
# missing, the program should handle the error gracefully by printing an appropriate 
# message such as "File not found. Please check the name.". Ensure both programs 
# use proper file handling (including the with statement) and exception handling 
# techniques.

import os
path = 'C:/Users/ANUP KUMAR OJHA/OneDrive/Documents/assgn_5_folder/diary1.txt'
if os.path.exists(path):
    print("File already exists. Diary entry not overwritten.")
else:
    try:
        with open(path, 'w') as f:
            note = input("Enter a diary note: ")
            current_date =input('Enter todays date :')
            f.write(f"Date: {current_date}\n")
            f.write(note)
        print("Diary entry saved successfully.")
    except Exception as e:
        print("Error while creating file:", e)
    if os.path.exists(path):
        print('File in documents:')
    with open(path,'r') as f:
        content=f.read()
        print(content)
