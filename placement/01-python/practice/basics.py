"""
Python Basics — Practice File
Run: python placement/01-python/practice/basics.py
"""

# === Variables & Types ===
# TODO: Create a variable for your name, age, and height
name = "Your Name"
age = 25
height = 5.9
is_student = True

# === Lists ===
# TODO: Create a list of 5 topics you'll study
topics = []
# Uncomment and complete:
# for i, topic in enumerate(topics, 1):
#     print(f"{i}. {topic}")

# === Functions ===
# TODO: Write a function that takes a list of numbers and returns the average
def average(numbers):
    pass  # Replace with your code

# === Classes ===
# TODO: Create a Student class with name, topics list, and a study method
class Student:
    def __init__(self, name):
        self.name = name
        self.topics = []
    
    def add_topic(self, topic):
        pass  # Add topic to list
    
    def study(self):
        pass  # Print what they're studying

# === Challenge: Matrix Multiplication ===
# TODO: Implement matrix multiplication without NumPy
def matrix_multiply(A, B):
    pass  # Return C = A * B

# === Test ===
if __name__ == "__main__":
    print("Python Basics Practice")
    print("======================")
    # Test your functions here
