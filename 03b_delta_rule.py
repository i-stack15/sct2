# Packages to install: pip install numpy

import numpy as np
import time
np.set_printoptions(precision=2)
x=np.zeros((3,))
weights=np.zeros((3,))
desired=np.zeros((3,))
actual=np.zeros((3,))
for i in range(0,3):
    x[i]=float(input("Initial inputs:"))
for i in range(0,3):
    weights[i]=float(input("Initial weights:"))
for i in range(0,3):
    desired[i]=float(input("Desired output:"))
a=float(input("Enter learning rate:"))
actual=x*weights
print("actual",actual)
print("desired",desired)

while True:
    if np.array_equal(desired,actual):
        break
    else:
        for i in range(0,3):
            weights[i]=weights[i]+a*(desired[i]-actual[i])
        actual=x*weights
        print("weights",weights)
        print("actual",actual)
        print("desired",desired)
print("*"*30)
print("Final output")
print("Corrected weights",weights)
print("actual",actual)
print("desired",desired)

# ABOUT THE CODE
# Practical 3b - Delta rule (supervised learning).
# User enters 3 inputs, 3 initial weights, 3 desired outputs and a learning rate.
# Weights are corrected repeatedly using w = w + a*(desired - actual) until the
# actual output equals the desired output.
# Working input: inputs 1,1,1; weights 1,1,1; desired 2,3,4; learning rate 1
