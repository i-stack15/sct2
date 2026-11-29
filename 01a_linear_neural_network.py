# Packages to install: none (pure Python)

x=float(input("Enter value of x:"))
w=float(input("Enter value of weight w:"))
b=float(input("Enter value of bias b:"))

net = int(w*x+b)
if(net<0):
    out=0
elif((net>=0)&(net<=1)):
    out =net
else:
    out=1
print("net=",net)
print("output=",out)

# ABOUT THE CODE
# Practical 1a - Simple linear neural network.
# Takes input x, weight w and bias b from the user, computes net = w*x + b
# and applies a clipped-linear (ramp) activation: output is 0 if net < 0,
# equal to net if 0 <= net <= 1, and 1 if net > 1.
