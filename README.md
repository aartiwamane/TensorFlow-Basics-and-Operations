# TensorFlow Basics and Operations

## Overview

This repository contains beginner-friendly Python programs demonstrating the fundamental concepts and operations of TensorFlow.

It focuses on understanding how TensorFlow handles tensors, performs mathematical computations, supports broadcasting, executes matrix operations, and calculates gradients using automatic differentiation.

These programs provide a practical introduction to TensorFlow and its applications in Machine Learning and Deep Learning.

## Concepts Covered

### 1. Tensor Creation
**File:** `TensorConstant.py`

- Creating constant tensors using `tf.constant()`.
- Understanding basic tensor representation.
- Working with integer values.

### 2. Tensor Arithmetic Operations
**File:** `TensorArithmetic.py`

Demonstrates basic mathematical operations using TensorFlow:

- Addition using `tf.add()`.
- Subtraction using `tf.subtract()`.
- Multiplication using `tf.multiply()`.
- Division using `tf.divide()`.

### 3. Tensor Broadcasting
**File:** `TensorBroadcast.py`

- Understanding TensorFlow broadcasting.
- Performing operations between vectors and scalar values.
- Broadcasting in addition and multiplication.

### 4. Tensor Operations
**File:** `TensorOperations.py`

- Creating matrices using `tf.constant()`.
- Matrix multiplication using `tf.matmul()`.
- Matrix transpose using `tf.transpose()`.

### 5. Automatic Differentiation
**File:** `TensorGradient.py`

- Understanding automatic differentiation.
- Working with trainable variables using `tf.Variable()`.
- Calculating gradients using `tf.GradientTape()`.

Example mathematical function:

`y = x² + 2x + 1`

The program calculates its derivative at x = 3, producing a gradient of 8.

## Technologies Used

- Python
- TensorFlow
- NumPy (used internally by TensorFlow for tensor output conversion)

## Project Structure

```text
TensorFlow-Basics-and-Operations/
│
├── TensorConstant.py
├── TensorArithmetic.py
├── TensorBroadcast.py
├── TensorOperations.py
├── TensorGradient.py
│
├── requirements.txt
└── README.md
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/TensorFlow-Basics-and-Operations.git
```

### Step 2: Navigate to the Project Directory

```bash
cd TensorFlow-Basics-and-Operations
```

### Step 3: Create a Virtual Environment (Recommended)

```bash
python -m venv tf_env
```

Activate it on Windows:

```bash
tf_env\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Programs

Execute each Python file individually:

```bash
python TensorConstant.py
```

```bash
python TensorArithmetic.py
```

```bash
python TensorBroadcast.py
```

```bash
python TensorOperations.py
```

```bash
python TensorGradient.py
```

## Learning Objectives

- Understand TensorFlow fundamentals.
- Learn tensor creation and manipulation.
- Perform mathematical operations using TensorFlow.
- Understand matrix computations and broadcasting.
- Explore automatic differentiation and gradient calculation.
- Build a foundation for implementing Machine Learning and Deep Learning models.

## Future Improvements

- Explore different tensor dimensions and data types.
- Implement tensor reshaping and slicing.
- Explore activation functions and neural network operations.
- Implement simple neural networks using TensorFlow.
- Understand forward propagation and backpropagation.

## Author

**Aarti Wamane**

GitHub: [@aartiwamane](https://github.com/aartiwamane)

---

This repository is created for learning and practicing fundamental TensorFlow concepts through hands-on Python implementations.
