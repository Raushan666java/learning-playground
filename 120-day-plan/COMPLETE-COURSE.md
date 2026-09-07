# COMPLETE AI/GENAI ENGINEER COURSE
## Theory → Code → Exercises → Interview Questions

---

# PHASE 1: PYTHON FOR AI/BACKEND

---

## Day 11: Pandas Advanced

### 1. GroupBy Operations ⭐⭐⭐⭐⭐

GroupBy splits data into groups and applies functions.

```python
import pandas as pd

data = {
    "department": ["IT", "IT", "HR", "HR", "Sales", "Sales"],
    "employee": ["Amit", "Rahul", "Priya", "Sara", "Bob", "Alice"],
    "salary": [30000, 40000, 35000, 45000, 50000, 55000]
}

df = pd.DataFrame(data)

# Average salary by department
print(df.groupby("department")["salary"].mean())
# department
# HR       40000.0
# IT       35000.0
# Sales    52500.0

# Multiple aggregations
print(df.groupby("department")["salary"].agg(["mean", "max", "min", "count"]))
```

### SQL Comparison
```sql
-- SQL
SELECT department, AVG(salary)
FROM employees
GROUP BY department;

-- Pandas equivalent
df.groupby("department")["salary"].mean()
```

### 2. Merging DataFrames ⭐⭐⭐⭐⭐

```python
# Two related tables
employees = pd.DataFrame({
    "emp_id": [1, 2, 3],
    "name": ["Amit", "Rahul", "Priya"],
    "dept_id": [101, 102, 101]
})

departments = pd.DataFrame({
    "dept_id": [101, 102, 103],
    "dept_name": ["IT", "HR", "Sales"]
})

# Merge (like SQL JOIN)
merged = pd.merge(employees, departments, on="dept_id")
print(merged)
#    emp_id   name  dept_id dept_name
# 0       1   Amit      101        IT
# 1       3  Priya      101        IT
# 2       2  Rahul      102        HR

# Left join
left_merged = pd.merge(employees, departments, on="dept_id", how="left")

# Right join
right_merged = pd.merge(employees, departments, on="dept_id", how="right")

# Outer join
outer_merged = pd.merge(employees, departments, on="dept_id", how="outer")
```

### 3. Handling Missing Values ⭐⭐⭐⭐⭐

```python
import numpy as np

df = pd.DataFrame({
    "name": ["Amit", "Rahul", "Priya", np.nan, "Bob"],
    "salary": [30000, np.nan, 35000, 40000, np.nan],
    "age": [25, 28, np.nan, 22, 30]
})

# Check missing values
print(df.isnull().sum())
# name      1
# salary    2
# age       1

# Drop rows with any missing
df_dropped = df.dropna()

# Drop rows where all values are missing
df_all_missing = df.dropna(how="all")

# Drop columns with missing
df_col_dropped = df.dropna(axis=1)

# Fill with specific value
df_filled = df.fillna(0)

# Fill with mean
df["salary"] = df["salary"].fillna(df["salary"].mean())

# Fill with forward fill (use previous value)
df["salary"] = df["salary"].ffill()

# Fill with backward fill (use next value)
df["salary"] = df["salary"].bfill()

# Interpolate (estimate between values)
df["salary"] = df["salary"].interpolate()
```

### 4. Apply and Lambda ⭐⭐⭐⭐

```python
df = pd.DataFrame({
    "name": ["Amit", "Rahul", "Priya"],
    "salary": [30000, 40000, 35000]
})

# Apply function to column
df["salary_category"] = df["salary"].apply(
    lambda x: "High" if x > 35000 else "Low"
)
print(df)
#     name  salary salary_category
# 0   Amit   30000             Low
# 1  Rahul   40000            High
# 2  Priya   35000             Low

# Apply to entire DataFrame
def add_tax(row):
    return row["salary"] * 0.1

df["tax"] = df.apply(add_tax, axis=1)

# Apply with multiple conditions
def categorize(row):
    if row["salary"] > 40000:
        return "Senior"
    elif row["salary"] > 30000:
        return "Mid"
    else:
        return "Junior"

df["level"] = df.apply(categorize, axis=1)
```

### 5. Pivot Tables ⭐⭐⭐

```python
data = {
    "date": ["2024-01", "2024-01", "2024-02", "2024-02"],
    "product": ["A", "B", "A", "B"],
    "sales": [100, 200, 150, 250]
}
df = pd.DataFrame(data)

# Pivot table
pivot = df.pivot_table(
    values="sales",
    index="date",
    columns="product",
    aggfunc="sum"
)
print(pivot)
# product    A    B
# date
# 2024-01  100  200
# 2024-02  150  250
```

### 6. String Operations ⭐⭐⭐

```python
df = pd.DataFrame({
    "name": ["Amit Kumar", "Rahul Singh", "Priya Sharma"],
    "email": ["amit@gmail.com", "rahul@yahoo.com", "priya@gmail.com"]
})

# String methods
df["first_name"] = df["name"].str.split(" ").str[0]
df["domain"] = df["email"].str.split("@").str[1]
df["name_upper"] = df["name"].str.upper()
df["name_lower"] = df["name"].str.lower()

# Contains
gmail_users = df[df["email"].str.contains("gmail")]
```

### 7. Date Operations ⭐⭐⭐

```python
df = pd.DataFrame({
    "date": ["2024-01-15", "2024-02-20", "2024-03-25"],
    "sales": [100, 200, 150]
})

# Convert to datetime
df["date"] = pd.to_datetime(df["date"])

# Extract components
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["day_name"] = df["date"].dt.day_name()

# Filter by date
jan_data = df[df["date"].dt.month == 1]
```

---

## Day 12: Matplotlib + Data Visualization

### 1. Line Plot ⭐⭐⭐⭐

```python
import matplotlib.pyplot as plt
import numpy as np

# Simple line plot
x = np.array([1, 2, 3, 4, 5])
y = np.array([10, 20, 15, 25, 30])

plt.plot(x, y)
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.title("Line Plot")
plt.show()
```

### 2. Multiple Lines ⭐⭐⭐

```python
x = np.array([1, 2, 3, 4, 5])
y1 = np.array([10, 20, 15, 25, 30])
y2 = np.array([5, 15, 10, 20, 25])

plt.plot(x, y1, label="Product A")
plt.plot(x, y2, label="Product B")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Sales Comparison")
plt.legend()
plt.show()
```

### 3. Bar Chart ⭐⭐⭐⭐

```python
departments = ["IT", "HR", "Sales", "Marketing"]
salaries = [35000, 40000, 52500, 38000]

plt.bar(departments, salaries, color=["blue", "green", "red", "orange"])
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.title("Average Salary by Department")
plt.show()
```

### 4. Histogram ⭐⭐⭐⭐

```python
salaries = np.random.normal(40000, 10000, 100)

plt.hist(salaries, bins=20, edgecolor="black")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.title("Salary Distribution")
plt.show()
```

### 5. Scatter Plot ⭐⭐⭐⭐

```python
experience = np.array([1, 2, 3, 4, 5, 6, 7, 8])
salary = np.array([20000, 25000, 35000, 45000, 55000, 65000, 75000, 85000])

plt.scatter(experience, salary)
plt.xlabel("Experience (years)")
plt.ylabel("Salary")
plt.title("Experience vs Salary")
plt.show()
```

### 6. Subplots ⭐⭐⭐

```python
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Plot 1
axes[0].plot([1, 2, 3], [10, 20, 30])
axes[0].set_title("Line Plot")

# Plot 2
axes[1].bar(["A", "B", "C"], [100, 200, 150])
axes[1].set_title("Bar Chart")

plt.tight_layout()
plt.show()
```

---

## Day 13: Requests + JSON + Async

### 1. HTTP Requests with Requests ⭐⭐⭐⭐⭐

```python
import requests

# GET request
response = requests.get("https://api.github.com/users/octocat")
print(response.status_code)  # 200
print(response.json())  # Parse JSON

# GET with parameters
params = {"q": "python", "sort": "stars"}
response = requests.get("https://api.github.com/search/repositories", params=params)
data = response.json()

# POST request
data = {"name": "Test", "email": "test@example.com"}
response = requests.post("https://httpbin.org/post", json=data)
print(response.json())

# Headers
headers = {"Authorization": "Bearer YOUR_TOKEN"}
response = requests.get("https://api.example.com/data", headers=headers)

# Error handling
try:
    response = requests.get("https://api.example.com/data", timeout=5)
    response.raise_for_status()  # Raise exception for 4xx/5xx
    data = response.json()
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request error: {e}")
```

### 2. JSON Operations ⭐⭐⭐⭐

```python
import json

# Python dict to JSON string
data = {"name": "Raushan", "age": 25, "skills": ["Python", "AI"]}
json_string = json.dumps(data, indent=2)
print(json_string)

# JSON string to Python dict
parsed = json.loads(json_string)
print(parsed["name"])

# Read JSON from file
with open("data.json", "r") as f:
    data = json.load(f)

# Write JSON to file
with open("output.json", "w") as f:
    json.dump(data, f, indent=2)
```

### 3. Type Hints ⭐⭐⭐⭐

```python
from typing import List, Dict, Optional, Union

# Basic type hints
def greet(name: str) -> str:
    return f"Hello, {name}"

def add(a: int, b: int) -> int:
    return a + b

# Complex types
def process_data(items: List[int]) -> Dict[str, int]:
    return {"sum": sum(items), "count": len(items)}

# Optional (can be None)
def find_user(user_id: int) -> Optional[str]:
    # Returns str or None
    pass

# Union (multiple types)
def get_value(key: str) -> Union[str, int]:
    # Returns str or int
    pass
```

### 4. Pydantic ⭐⭐⭐⭐⭐

```python
from pydantic import BaseModel, EmailStr, validator
from typing import Optional

# Define data model
class User(BaseModel):
    name: str
    age: int
    email: EmailStr
    salary: Optional[float] = None

    @validator("age")
    def age_must_be_positive(cls, v):
        if v < 0:
            raise ValueError("Age must be positive")
        return v

# Create user
user = User(name="Raushan", age=25, email="raushan@example.com")
print(user.name)
print(user.dict())  # Convert to dict

# Validate data
try:
    user = User(name="Raushan", age=-5, email="invalid")
except Exception as e:
    print(e)  # Validation error
```

---

## Day 14: Decorators + Generators + Exceptions

### 1. Decorators ⭐⭐⭐⭐⭐

```python
import time
from functools import wraps

# Basic decorator
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end-start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

slow_function()

# Decorator with arguments
def retry(max_attempts=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"Attempt {attempt + 1} failed: {e}")
        return wrapper
    return decorator

@retry(max_attempts=3)
def unstable_function():
    import random
    if random.random() < 0.7:
        raise ValueError("Random failure")
    return "Success"
```

### 2. Generators ⭐⭐⭐⭐

```python
# Generator function
def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i += 1

# Use generator
for num in count_up_to(5):
    print(num)  # 1, 2, 3, 4, 5

# Generator expression
squares = (x**2 for x in range(10))
print(sum(squares))  # 285

# Reading large files efficiently
def read_large_file(file_path):
    with open(file_path, "r") as file:
        for line in file:
            yield line.strip()
```

### 3. Exception Handling ⭐⭐⭐⭐⭐

```python
# Basic try-except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")

# Multiple exceptions
try:
    value = int(input("Enter a number: "))
    result = 100 / value
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e:
    print(f"Unexpected error: {e}")
else:
    print(f"Result: {result}")
finally:
    print("This always runs")

# Custom exceptions
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Cannot withdraw {amount}, balance is {balance}")

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

try:
    new_balance = withdraw(1000, 1500)
except InsufficientFundsError as e:
    print(e)
```

---

# PHASE 2: BACKEND ENGINEERING

---

## Day 15-17: FastAPI

### 1. Basic FastAPI App ⭐⭐⭐⭐⭐

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
```

### 2. Request Body ⭐⭐⭐⭐⭐

```python
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class User(BaseModel):
    name: str
    age: int
    email: str
    salary: Optional[float] = None

@app.post("/users/")
def create_user(user: User):
    return {
        "message": f"User {user.name} created",
        "user": user.dict()
    }

@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    return {
        "message": f"User {user_id} updated",
        "user": user.dict()
    }

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    return {"message": f"User {user_id} deleted"}
```

### 3. Database with SQLAlchemy ⭐⭐⭐⭐

```python
from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

DATABASE_URL = "postgresql://user:password@localhost/dbname"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/users/")
def create_user(name: str, email: str, db: Session = Depends(get_db)):
    user = User(name=name, email=email)
    db.add(user)
    db.commit()
    return {"message": "User created"}

@app.get("/users/")
def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users
```

---

## Day 18: Authentication/JWT

```python
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
import jwt
from datetime import datetime, timedelta

app = FastAPI()
security = HTTPBearer()

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"

class User(BaseModel):
    username: str
    password: str

def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=24)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.post("/login")
def login(user: User):
    # Verify user from database
    if user.username == "admin" and user.password == "password":
        token = create_token({"sub": user.username})
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/protected")
def protected_route(user: dict = Depends(verify_token)):
    return {"message": f"Hello {user['sub']}"}
```

---

## Day 21-22: Redis

```python
import redis
import json

# Connect to Redis
r = redis.Redis(host='localhost', port=6379, db=0)

# Set/Get
r.set("user:1", json.dumps({"name": "Raushan", "age": 25}))
user = json.loads(r.get("user:1"))

# Cache with expiry
r.setex("cache:data", 300, json.dumps(data))  # 5 minutes

# Check if key exists
if r.exists("cache:data"):
    data = json.loads(r.get("cache:data"))

# Delete
r.delete("cache:data")

# Cache decorator
from functools import wraps

def cache(ttl=300):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            key = f"{func.__name__}:{str(args)}:{str(kwargs)}"
            cached = r.get(key)
            if cached:
                return json.loads(cached)
            result = func(*args, **kwargs)
            r.setex(key, ttl, json.dumps(result))
            return result
        return wrapper
    return decorator

@cache(ttl=60)
def get_user_data(user_id):
    # Expensive database query
    return {"id": user_id, "name": "Raushan"}
```

---

## Day 24-25: Docker

### Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Docker Compose
```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/mydb
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis

  db:
    image: postgres:14
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: mydb
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:alpine

volumes:
  postgres_data:
```

### Commands
```bash
# Build image
docker build -t myapp .

# Run container
docker run -p 8000:8000 myapp

# Docker compose
docker-compose up -d
docker-compose down
docker-compose logs -f
```

---

# PHASE 3: MATH & ML FUNDAMENTALS

---

## Day 29-30: Linear Algebra + Statistics

### Linear Algebra
```python
import numpy as np

# Vector operations
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Dot product (fundamental to ML)
dot_product = np.dot(a, b)  # 32

# Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
C = A @ B  # or np.dot(A, B)

# Determinant
det = np.linalg.det(A)

# Inverse
inv = np.linalg.inv(A)

# Eigenvalues
eigenvalues, eigenvectors = np.linalg.eig(A)
```

### Statistics
```python
import numpy as np
from scipy import stats

data = np.array([20, 25, 30, 35, 40, 45, 50])

# Central tendency
mean = np.mean(data)
median = np.median(data)
mode = stats.mode(data)

# Spread
variance = np.var(data)
std_dev = np.std(data)

# Percentiles
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)

# Correlation
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 5, 4, 5])
correlation = np.corrcoef(x, y)[0, 1]
```

---

# PHASE 4: MACHINE LEARNING

---

## Day 36-37: Linear Regression

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Dataset
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([18000, 25000, 32000, 45000, 60000, 70000, 80000, 95000, 110000, 125000])

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
print(f"MAE: {mean_absolute_error(y_test, predictions)}")
print(f"MSE: {mean_squared_error(y_test, predictions)}")
print(f"RMSE: {np.sqrt(mean_squared_error(y_test, predictions))}")
print(f"R²: {r2_score(y_test, predictions)}")

# Coefficients
print(f"Coefficient: {model.coef_[0]}")
print(f"Intercept: {model.intercept_}")

# Predict new value
new_pred = model.predict([[6]])
print(f"Predicted salary for 6 years: {new_pred[0]}")
```

---

## Day 38: Logistic Regression

```python
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Dataset (pass/fail based on hours studied)
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])  # 0=fail, 1=pass

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)

# Evaluate
print(f"Accuracy: {accuracy_score(y_test, predictions)}")
print(classification_report(y_test, predictions))

# Predict new
new_pred = model.predict([[7]])
print(f"Prediction for 7 hours: {'Pass' if new_pred[0] == 1 else 'Fail'}")
```

---

## Day 39-40: Decision Trees + Random Forest + XGBoost

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np

# Dataset
X = np.array([
    [25, 50000, 3],
    [30, 60000, 5],
    [35, 80000, 7],
    [40, 90000, 10],
    [45, 100000, 12]
])
y = np.array([0, 0, 1, 1, 1])  # 0=no promotion, 1=promotion

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Decision Tree
dt_model = DecisionTreeClassifier(max_depth=3)
dt_model.fit(X_train, y_train)
dt_pred = dt_model.predict(X_test)
print(f"Decision Tree Accuracy: {accuracy_score(y_test, dt_pred)}")

# Random Forest
rf_model = RandomForestClassifier(n_estimators=100, max_depth=3)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
print(f"Random Forest Accuracy: {accuracy_score(y_test, rf_pred)}")

# XGBoost
from xgboost import XGBClassifier
xgb_model = XGBClassifier(n_estimators=100, max_depth=3)
xgb_model.fit(X_train, y_train)
xgb_pred = xgb_model.predict(X_test)
print(f"XGBoost Accuracy: {accuracy_score(y_test, xgb_pred)}")
```

---

## Day 44-45: Feature Engineering

```python
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder

df = pd.DataFrame({
    "age": [25, 30, 35, 40, 45],
    "salary": [30000, 40000, 50000, 60000, 70000],
    "department": ["IT", "HR", "IT", "Sales", "HR"],
    "experience": [3, 5, 7, 10, 12]
})

# 1. Scaling (Standardization)
scaler = StandardScaler()
df[["salary_scaled", "experience_scaled"]] = scaler.fit_transform(
    df[["salary", "experience"]]
)

# 2. Encoding categorical
le = LabelEncoder()
df["department_encoded"] = le.fit_transform(df["department"])

# 3. One-Hot Encoding
df_onehot = pd.get_dummies(df, columns=["department"])

# 4. Feature creation
df["salary_per_year_experience"] = df["salary"] / df["experience"]
df["age_group"] = pd.cut(df["age"], bins=[0, 30, 40, 100], labels=["Junior", "Mid", "Senior"])

# 5. Binning
df["salary_bin"] = pd.qcut(df["salary"], q=3, labels=["Low", "Medium", "High"])

print(df)
```

---

# PHASE 5: DEEP LEARNING

---

## Day 51-52: Neural Networks Basics

```python
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
import numpy as np

# Simple neural network for regression
class SimpleNN(nn.Module):
    def __init__(self, input_size):
        super(SimpleNN, self).__init__()
        self.layer1 = nn.Linear(input_size, 64)
        self.layer2 = nn.Linear(64, 32)
        self.output = nn.Linear(32, 1)
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.relu(self.layer1(x))
        x = self.relu(self.layer2(x))
        x = self.output(x)
        return x

# Dataset
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]], dtype=np.float32)
y = np.array([18000, 25000, 32000, 45000, 60000, 70000, 80000, 95000, 110000, 125000], dtype=np.float32)

# Convert to tensors
X_tensor = torch.tensor(X)
y_tensor = torch.tensor(y).reshape(-1, 1)

# Create model
model = SimpleNN(1)
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)

# Train
for epoch in range(1000):
    optimizer.zero_grad()
    outputs = model(X_tensor)
    loss = criterion(outputs, y_tensor)
    loss.backward()
    optimizer.step()

    if (epoch + 1) % 100 == 0:
        print(f"Epoch {epoch+1}, Loss: {loss.item():.4f}")

# Predict
with torch.no_grad():
    prediction = model(torch.tensor([[6.0]]))
    print(f"Prediction for 6: {prediction.item()}")
```

---

## Day 57-58: Transformers

```python
import torch
import torch.nn as nn
import math

class TransformerBlock(nn.Module):
    def __init__(self, embed_size, heads, dropout):
        super(TransformerBlock, self).__init__()
        self.attention = nn.MultiheadAttention(embed_size, heads)
        self.norm1 = nn.LayerNorm(embed_size)
        self.norm2 = nn.LayerNorm(embed_size)
        self.feed_forward = nn.Sequential(
            nn.Linear(embed_size, embed_size * 4),
            nn.ReLU(),
            nn.Linear(embed_size * 4, embed_size)
        )
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        attention = self.attention(x, x, x)[0]
        x = self.norm1(attention + x)
        feed_forward = self.feed_forward(x)
        x = self.norm2(feed_forward + x)
        return self.dropout(x)

# Example usage
embed_size = 512
heads = 8
dropout = 0.1

block = TransformerBlock(embed_size, heads, dropout)
x = torch.randn(10, 32, embed_size)  # (seq_len, batch, embed_size)
output = block(x)
print(output.shape)
```

---

# PHASE 6: GenAI/LLM

---

## Day 61-62: LLM Fundamentals + OpenAI API

```python
from openai import OpenAI
import os

# Set API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Basic completion
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is machine learning?"}
    ],
    temperature=0.7,
    max_tokens=500
)
print(response.choices[0].message.content)

# Streaming
stream = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "Explain Python decorators"}
    ],
    stream=True
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")

# Function calling
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather for a location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {"type": "string", "description": "City name"}
                },
                "required": ["location"]
            }
        }
    }
]

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "What's the weather in Mumbai?"}],
    tools=tools,
    tool_choice="auto"
)
```

---

# PHASE 7: RAG

---

## Day 71-76: RAG Pipeline

```python
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA

# 1. Load document
loader = PyPDFLoader("document.pdf")
documents = loader.load()

# 2. Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len
)
chunks = text_splitter.split_documents(documents)

# 3. Create embeddings
embeddings = OpenAIEmbeddings()

# 4. Store in vector database
vectorstore = Chroma.from_documents(chunks, embeddings)

# 5. Create retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 6. Create QA chain
llm = ChatOpenAI(model="gpt-3.5-turbo")
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever
)

# 7. Query
query = "What is the main topic of this document?"
answer = qa_chain.run(query)
print(answer)
```

---

# PHASE 8: AI AGENTS

---

## Day 86-88: Tool Calling + Agent Loops

```python
from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI

# Define tools
def search_database(query):
    # Search your database
    return f"Results for: {query}"

def calculate(expression):
    return str(eval(expression))

tools = [
    Tool(
        name="Database Search",
        func=search_database,
        description="Search the product database"
    ),
    Tool(
        name="Calculator",
        func=calculate,
        description="Calculate mathematical expressions"
    )
]

# Create agent
llm = OpenAI(temperature=0)
agent = initialize_agent(
    tools,
    llm,
    agent="zero-shot-react-description",
    verbose=True
)

# Run agent
result = agent.run("What products cost more than 1000?")
print(result)
```

---

## Day 95-98: LangGraph

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
import operator

# Define state
class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
    next_action: str

# Define nodes
def researcher(state):
    # Research logic
    return {"messages": ["Research complete"], "next_action": "writer"}

def writer(state):
    # Writing logic
    return {"messages": ["Content written"], "next_action": "reviewer"}

def reviewer(state):
    # Review logic
    return {"messages": ["Review complete"], "next_action": "end"}

# Build graph
workflow = StateGraph(AgentState)

workflow.add_node("researcher", researcher)
workflow.add_node("writer", writer)
workflow.add_node("reviewer", reviewer)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "writer")
workflow.add_edge("writer", "reviewer")
workflow.add_conditional_edges(
    "reviewer",
    lambda x: x["next_action"],
    {"end": END}
)

app = workflow.compile()

# Run
result = app.invoke({"messages": [], "next_action": ""})
```

---

# INTERVIEW QUESTIONS BY PHASE

---

## Phase 1: Python
1. What is the difference between a list and a tuple?
2. What are decorators and when would you use them?
3. What is the difference between `*args` and `**kwargs`?
4. What is a generator and why is it memory efficient?
5. What is GIL and how does it affect Python?

## Phase 2: Backend
1. What is the difference between REST and GraphQL?
2. How does JWT authentication work?
3. What is the purpose of middleware?
4. How would you design a rate limiter?
5. What is the difference between SQL and NoSQL?

## Phase 3: Math
1. What is gradient descent and how does it work?
2. What is the difference between correlation and causation?
3. What is overfitting and how do you prevent it?
4. What is the bias-variance tradeoff?
5. Explain the dot product and its importance in ML

## Phase 4: ML
1. What is the difference between regression and classification?
2. How does Random Forest reduce overfitting?
3. What is cross-validation and why is it important?
4. Explain precision vs recall
5. What is feature engineering?

## Phase 5: Deep Learning
1. What is backpropagation?
2. What is the vanishing gradient problem?
3. How do transformers differ from RNNs?
4. What is attention mechanism?
5. What is the purpose of activation functions?

## Phase 6: GenAI/LLM
1. What are tokens in LLMs?
2. What is temperature in LLMs?
3. What is the difference between GPT-3.5 and GPT-4?
4. What is prompt engineering?
5. What is function calling?

## Phase 7: RAG
1. What is RAG and why is it used?
2. What are embeddings?
3. What is the difference between similarity search and keyword search?
4. What is chunking and how do you choose chunk size?
5. How do you evaluate RAG performance?

## Phase 8: Agents
1. What is an AI agent?
2. What is the ReAct pattern?
3. What is the difference between LangChain and LangGraph?
4. How do you handle agent errors?
5. What is human-in-the-loop?

---

# EXERCISES BY PHASE

---

## Phase 1: Python
1. Create a decorator that logs function execution time
2. Write a generator that yields Fibonacci numbers
3. Build a Pydantic model with validation
4. Create a context manager for database connections

## Phase 2: Backend
1. Build a FastAPI app with CRUD operations
2. Implement JWT authentication
3. Create a Redis caching layer
4. Write a Dockerfile for your application

## Phase 3: Math
1. Implement gradient descent from scratch
2. Calculate correlation between two variables
3. Implement a simple linear regression without sklearn

## Phase 4: ML
1. Build a complete ML pipeline
2. Compare multiple algorithms on the same dataset
3. Implement feature selection techniques
4. Create a classification report

## Phase 5: Deep Learning
1. Build a neural network in PyTorch
2. Implement a simple transformer
3. Train a model on a real dataset

## Phase 6: GenAI
1. Build a chatbot using OpenAI API
2. Implement function calling
3. Create a prompt template system

## Phase 7: RAG
1. Build a complete RAG pipeline
2. Implement different chunking strategies
3. Compare vector databases

## Phase 8: Agents
1. Build a tool-calling agent
2. Create a multi-step workflow with LangGraph
3. Implement memory in an agent
