# Packages to install: none (pure Python)

n = int(input("Enter number of elements : "))

print("Enter the inputs:")
inputs = []
for i in range(0, n):
    ele = float(input())
    inputs.append(ele)
print(inputs)

print("Enter the weights:")
weights = []
for i in range(0, n):
    ele = float(input())
    weights.append(ele)
print(weights)

b=float(input("Enter bias value:"))
print("The net input can be calculated as Yin = b + x1w1 + x2w2:")

Yin = []
for i in range(0, n):
    Yin.append(inputs[i]*weights[i])
print(round((sum(Yin)+b),3))

# ABOUT THE CODE
# Practical 1b (Problem statement) - Net input of a neuron with bias.
# Net input Yin = b + x1*w1 + x2*w2 + ...
# Example: inputs [0.2, 0.6], weights [0.3, 0.7], bias 0.45 -> Yin = 0.93
