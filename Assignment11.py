# Discrete Structures (CSCI 220)
# July 2024
# Assignment 11 - Linear Homogeneous Recurrences
# Andrew Haller

import numpy as np
import math

def solve_recurrence(desc, c1, c0, a0, a1):
    print(desc)
    recurrence = f"a(n) ={c1}*a(n-1) + {c0}a(n-2)"
    print(f"The initial conditions are: a(0) = {a0}, a(1) = {a1}")
    characteristic_equation = "r^2 - " + ("" if c1 == 1 else f"{c1}r") + f"{c0}"
    print("characteristic equation is", characteristic_equation)
    a = 1
    b = -1 * c1
    c = -1 * c0
    temp = math.sqrt(b**2 - 4*a*c)
    r1 = ((-1 * b) + temp) / (2*a)
    r2 = ((-1 * b) - temp) / (2*a)
    print("The roots are ", r1, r2)
    distinct = r1 != r2
    A = np.array([[r1 ** 0, (0 if not distinct else 1) * r2 ** 0], [r1 ** 1, (1 if not distinct else 1) * r2 ** 1]])
    B = np.array([a0, a1])
    X = np.linalg.solve(A, B)
    print("The coefficients are", X[0], X[1])
    formula = "a(n) = " + str(X[0]) + "*" + str(r1) + "^n" + " + " + str(X[1]) + "*" + ("n*" if not distinct else "") + str(r2) + "^n"
    print("The closed-form formulas is", formula)
    a2_recurrence = c1*a1 + c0*a0
    a2_formula = X[0]*r1**2 + X[1]*(2 if not distinct else 1)*r2**2
    print("a2_recurrence", a2_recurrence)
    print("a2_formula", a2_formula)
    print()

def main():
    solve_recurrence("Fibonacci series", "a(n)", "a(n-1)", "a(n-2)")

 if __name__ == "__main__":
     main():