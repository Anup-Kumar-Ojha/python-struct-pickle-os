# Write a Python program that performs direct binary read and write operations using
# the struct module. The program should save a list of integers into a binary file and
# then read them back to confirm correctness.
# Input:
# [10, 20, 30, 40, 50]
# Output:
# Integers written to binary file successfully.
# Integers read from file: [10, 20, 30, 40, 50].

from struct import pack, unpack
def write_file(fname, li):
    with open(fname, 'wb') as f:
        for item in li:
            f.write(pack('i', item)) 
    print("Integers written to binary file successfully.")

def read_file(fname):
    res = []
    with open(fname, 'rb') as f:
        while True:
            data = f.read(4)  
            if not data:
                break
            res.append(unpack('i', data)[0])
    return res
write_file('C:/Users/ANUP KUMAR OJHA/OneDrive/Documents/assgn_5_folder/q7.txt',[10, 20, 30, 40, 50])
read_file('C:/Users/ANUP KUMAR OJHA/OneDrive/Documents/assgn_5_folder/q7.txt')