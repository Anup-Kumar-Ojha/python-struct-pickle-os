# Write a Python program to compare storing fixed-length vs. variable-length strings
# in a file.
# • Save a string in fixed length (20 characters padded with spaces).
# • Save another string in variable length.
# Read both back and explain the storage difference.
# Input:
# String: "Python"
# Output:
# Fixed length storage: 'Python ' (20 bytes)
# Variable length storage: 'Python' (6 bytes).

# String input
text = "Python"

# Fixed length = 20 characters
fixed_length = text.ljust(20)

# Write to file
with open("strings.dat", "wb") as f:
    # Fixed-length string
    f.write(fixed_length.encode("utf-8"))
    
    # Variable-length string
    f.write(text.encode("utf-8"))

# Read from file
with open("strings.dat", "rb") as f:
    fixed_read = f.read(20).decode("utf-8")
    variable_read = f.read().decode("utf-8")

# Display results
print("Fixed length storage:", repr(fixed_read), "(20 bytes)")
print("Variable length storage:", repr(variable_read), f"({len(variable_read)} bytes)")
