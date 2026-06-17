# Write a Python program that uses the Pickling module.
# • Pickle a dictionary containing student records (name, age, grade) into a
# binary file.
# • Unpickle the data and display it.
# Input:
# {"Alice": (20, "A"), "Bob": (19, "B"), "Charlie": (21, "A")}
# Output:
# Pickled data saved successfully.
# Unpickled data: {'Alice': (20, 'A'), 'Bob': (19, 'B'), 'Charlie': (21, 'A')}

import pickle

# Student records dictionary
students = {
    "Alice": (20, "A"),
    "Bob": (19, "B"),
    "Charlie": (21, "A")
}

# Pickling (writing to binary file)
with open("students.dat", "wb") as f:
    pickle.dump(students, f)
    print("Pickled data saved successfully.")

# Unpickling (reading from binary file)
with open("students.dat", "rb") as f:
    data = pickle.load(f)
    print("Unpickled data:", data)
