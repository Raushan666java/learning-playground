# Python Fundamentals — Start Here
# Run: python basic.py

# --- Variables & Types ---
name = "AI Engineer"
age = 25
height = 5.9
is_learning = True

print(f"Hello {name}, age {age}, height {height}")

# --- Lists & Loops ---
topics = ["Python", "ML", "DL", "GenAI", "System Design"]
for i, topic in enumerate(topics, 1):
    print(f"{i}. {topic}")

# --- Functions ---
def greet(name: str) -> str:
    return f"Welcome {name}, let's build AI!"

print(greet("Learner"))

# --- Classes ---
class MLModel:
    def __init__(self, name: str):
        self.name = name
        self.trained = False

    def train(self, data: list):
        print(f"Training {self.name} on {len(data)} samples...")
        self.trained = True

    def predict(self, x: float) -> float:
        return 2.0 * x + 1.0 if self.trained else 0.0

model = MLModel("LinearRegression")
model.train([1, 2, 3, 4, 5])
print(f"Predict(3) = {model.predict(3)}")

# --- NumPy Style (manual) ---
def dot_product(a: list, b: list) -> float:
    return sum(x * y for x, y in zip(a, b))

def matrix_multiply(A: list, B: list) -> list:
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]

X = [[1, 2], [3, 4]]
Y = [[5, 6], [7, 8]]
print(f"Matrix multiply: {matrix_multiply(X, Y)}")

# --- Read a CSV (simulated) ---
csv_data = """x,y
1,2
2,4
3,6
4,8"""
rows = [line.split(",") for line in csv_data.strip().split("\n")[1:]]
X_vals = [int(r[0]) for r in rows]
y_vals = [int(r[1]) for r in rows]
print(f"Data: X={X_vals}, y={y_vals}")
