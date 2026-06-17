# Write a program to demonstrate the difference between Big Endian and Little
# Endian byte ordering using the struct module. Store the same integer in both formats
# and display the raw byte sequences.
# Input:
# 1025
# Output:
# Little Endian: b'\x01\x04'
# Big Endian: b'\x04\x01'.

import struct

# Input integer
number = 1025

# Pack integer in Little Endian (2 bytes, unsigned short)
little_endian = struct.pack('<H', number)

# Pack integer in Big Endian (2 bytes, unsigned short)
big_endian = struct.pack('>H', number)

# Display raw byte sequences
print("Little Endian:", little_endian)
print("Big Endian:", big_endian)
