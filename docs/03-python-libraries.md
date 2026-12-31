# Python Libraries: NumPy, Pandas and Matplotlib

## 1. Objective

The objective of this task was to explore essential Python libraries used in data analysis and AI development.

## 2. NumPy

NumPy is a Python library used for numerical computing and working with arrays.

### Practical Exercise

```python
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print("Array:", numbers)
print("Mean:", np.mean(numbers))
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))
```

### Output

```text
Array: [10 20 30 40 50]
Mean: 30.0
Maximum: 50
Minimum: 10
```

### Important Functions

- `np.array()` – Creates an array.
- `np.mean()` – Calculates the average.
- `np.max()` – Returns the maximum value.
- `np.min()` – Returns the minimum value.
- `np.sum()` – Calculates the sum.
- `np.median()` – Calculates the median.
- `np.std()` – Calculates standard deviation.
- `np.zeros()` – Creates an array of zeros.
- `np.ones()` – Creates an array of ones.
- `np.arange()` – Creates a sequence of values.

## 3. Pandas

Pandas is a Python library used for data manipulation and analysis.

It provides two important data structures:

- **Series:** A one-dimensional labelled data structure.
- **DataFrame:** A two-dimensional structure containing rows and columns.

### Practical Exercise

```python
import pandas as pd

data = {
    "Name": ["Ali", "Ahmed", "Sara", "Usman"],
    "Age": [22, 24, 21, 23],
    "Marks": [85, 90, 88, 75]
}

df = pd.DataFrame(data)

print(df)
```

### Data Analysis

```python
# Calculate average marks
average = df["Marks"].mean()

# Find highest marks
highest = df["Marks"].max()

# Find lowest marks
lowest = df["Marks"].min()

# Filter students with marks above 80
high_scorers = df[df["Marks"] > 80]

# Sort students by marks
sorted_df = df.sort_values(
    by="Marks",
    ascending=False
)

print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
print(high_scorers)
print(sorted_df)
```

### Important Functions

- `pd.DataFrame()` – Creates a DataFrame.
- `df.head()` – Displays the first rows.
- `df.shape` – Returns the number of rows and columns.
- `df.info()` – Displays DataFrame information.
- `df.describe()` – Provides statistical summaries.
- `df.isnull().sum()` – Counts missing values.
- `df.sort_values()` – Sorts data.
- `df.mean()` – Calculates averages.

## 4. Matplotlib

Matplotlib is a Python library used for data visualisation.

It helps represent numerical information through charts and graphs.

### Bar Chart Exercise

```python
import matplotlib.pyplot as plt

names = ["Ali", "Ahmed", "Sara", "Usman"]
marks = [85, 90, 88, 75]

plt.bar(names, marks)

plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()
```

### Pie Chart Exercise

```python
subjects = ["Python", "Math", "AI", "Database"]
scores = [90, 75, 85, 80]

plt.pie(
    scores,
    labels=subjects,
    autopct="%1.1f%%"
)

plt.title("Subject Performance")

plt.show()
```

## 5. Key Learnings

- Learned how NumPy arrays work.
- Practised basic numerical calculations.
- Created Pandas DataFrames.
- Performed basic data filtering and sorting.
- Calculated statistical values from datasets.
- Created bar charts and pie charts using Matplotlib.

## 6. Outcome

Successfully imported and practised three important Python libraries used in data analysis and AI development.