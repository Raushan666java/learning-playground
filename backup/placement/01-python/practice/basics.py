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
topics = ["Python", "DSA", "Machine Learning", "System Design", "Docker"]
for i, topic in enumerate(topics, 1):
    print(f"{i}. {topic}")

# === Functions ===
# Average of a list, handling the empty case.
def average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

# === Classes ===
class Student:
    def __init__(self, name):
        self.name = name
        self.topics = []

    def add_topic(self, topic):
        self.topics.append(topic)

    def study(self):
        print(f"{self.name} is studying: {', '.join(self.topics)}")

# === Challenge: Matrix Multiplication ===
# Classic triple-nested loop: C[i][j] = sum over k of A[i][k] * B[k][j]
def matrix_multiply(A, B):
    rows_a, cols_a = len(A), len(A[0])
    rows_b, cols_b = len(B), len(B[0])
    if cols_a != rows_b:
        raise ValueError("Incompatible dimensions: A cols must equal B rows")
    # result is rows_a x cols_b, initialized to zeros
    C = [[0] * cols_b for _ in range(rows_a)]
    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                C[i][j] += A[i][k] * B[k][j]
    return C

# === Test ===
if __name__ == "__main__":
    print("Python Basics Practice")
    print("======================")
    print("Topics:")
    for i, topic in enumerate(topics, 1):
        print(f"  {i}. {topic}")
    print(f"Average of [10, 20, 30]: {average([10, 20, 30])}")
    print(f"Average of []:           {average([])}")
    s = Student("Raushan")
    s.add_topic("RAG")
    s.add_topic("Agents")
    s.study()
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    print(f"A x B: {matrix_multiply(A, B)}")
