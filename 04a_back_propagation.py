
import numpy as np
import math

np.set_printoptions(precision=4, suppress=True)

v1 = np.array([0.6, 0.3])
v2 = np.array([-0.1, 0.4])
w = np.array([-0.2, 0.4, 0.1])

b1 = 0.3
b2 = 0.5

x1 = 0.0
x2 = 1.0
alpha = 0.25

print("Calculate net input to hidden neuron z1")

zin1 = b1 + x1 * v1[0] + x2 * v2[0]
print("zin1 =", round(zin1, 4))

print("Calculate net input to hidden neuron z2")

zin2 = b2 + x1 * v1[1] + x2 * v2[1]
print("zin2 =", round(zin2, 4))

print("\nApply activation function to calculate hidden outputs")

z1 = round(1 / (1 + math.exp(-zin1)), 4)
z2 = round(1 / (1 + math.exp(-zin2)), 4)

print("z1 =", z1)
print("z2 =", z2)

print("\nCalculate net input to output layer")

yin = w[0] + z1 * w[1] + z2 * w[2]
print("yin =", yin)

print("\nCalculate net output")

y = 1 / (1 + math.exp(-yin))
print("y =", y)

fyin = y * (1 - y)
dk = (1 - y) * fyin

print("\nOutput error delta")
print("fyin =", fyin)
print("dk =", dk)

dw1 = alpha * dk * z1
dw2 = alpha * dk * z2
dw0 = alpha * dk

print("\nCalculate error portion for hidden layer")

din1 = dk * w[1]
din2 = dk * w[2]

print("din1 =", din1)
print("din2 =", din2)

print("\nCalculate hidden layer deltas")

fzin1 = z1 * (1 - z1)
d1 = din1 * fzin1

fzin2 = z2 * (1 - z2)
d2 = din2 * fzin2

print("fzin1 =", fzin1)
print("fzin2 =", fzin2)
print("d1 =", d1)
print("d2 =", d2)

print("\nCalculate changes in input-to-hidden weights")

dv11 = alpha * d1 * x1
dv21 = alpha * d1 * x2
dv01 = alpha * d1

dv12 = alpha * d2 * x1
dv22 = alpha * d2 * x2
dv02 = alpha * d2

print("dv11 =", dv11)
print("dv21 =", dv21)
print("dv01 =", dv01)
print("dv12 =", dv12)
print("dv22 =", dv22)
print("dv02 =", dv02)

print("\nUpdate input-to-hidden weights")

v1[0] = v1[0] + dv11
v1[1] = v1[1] + dv12

v2[0] = v2[0] + dv21
v2[1] = v2[1] + dv22

print("v1 =", v1)
print("v2 =", v2)

print("\nUpdate hidden-to-output weights")

w[1] = w[1] + dw1
w[2] = w[2] + dw2
w[0] = w[0] + dw0

print("w =", w)

print("\nUpdate biases")

b1 = b1 + dv01
b2 = b2 + dv02

print("bias b1 =", b1)
print("bias b2 =", b2)

print("\nBackpropagation completed successfully.")

# Description: Performs forward propagation, calculates output
# and hidden layer errors, and updates weights and biases
# using one iteration of the backpropagation algorithm.
