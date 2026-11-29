# Packages to install: none (pure Python)

n = int(input("Enter number of elements : "))

print("Enter the inputs")
inputs = []
for i in range(0, n):
    ele = float(input())
    inputs.append(ele)
print(inputs)

print("Enter the weights")
weights = []
for i in range(0, n):
    ele = float(input())
    weights.append(ele)
print(weights)

print("The net input can be calculated as Yin = x1w1 + x2w2 + x3w3")

Yin = []
for i in range(0, n):
    Yin.append(inputs[i]*weights[i])
print(round(sum(Yin),3))

# ABOUT THE CODE
# Practical 1b - Net input of a neuron without bias.
# User enters the number of inputs, then the inputs and the weights.
# Net input Yin = x1*w1 + x2*w2 + ... + xn*wn.
# Example: inputs [0.3, 0.5, 0.6], weights [0.2, 0.1, -0.3] -> Yin = -0.07
