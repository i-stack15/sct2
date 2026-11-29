# Packages to install: pip install numpy

import numpy as np
print('Enter weights')
w11=int(input('Weight w11='))
w12=int(input('weight w12='))
w21=int(input('Weight w21='))
w22=int(input('weight w22='))
v1=int(input('weight v1='))
v2=int(input('weight v2='))
print('Enter Threshold Value')
theta=int(input('theta='))
x1=np.array([0, 0, 1, 1])
x2=np.array([0, 1, 0, 1])
z=np.array([0, 1, 1, 0])
con=1
y1=np.zeros((4,))
y2=np.zeros((4,))
y=np.zeros((4,))
while con==1:
    zin1=np.zeros((4,))
    zin2=np.zeros((4,))
    zin1=x1*w11+x2*w21
    zin2=x1*w21+x2*w22
    print("z1",zin1)
    print("z2",zin2)
    for i in range(0,4):
        if zin1[i]>=theta:
            y1[i]=1
        else:
            y1[i]=0
        if zin2[i]>=theta:
            y2[i]=1
        else:
            y2[i]=0
    yin=np.array([])
    yin=y1*v1+y2*v2
    for i in range(0,4):
        if yin[i]>=theta:
            y[i]=1
        else:
            y[i]=0

    print("yin",yin)
    print('Output of Net')
    y=y.astype(int)
    print("y",y)
    print("z",z)

    if np.array_equal(y,z):
        con=0
    else:
        print("Net is not learning enter another set of weights and Threshold value")
        w11=int(input("Weight w11="))
        w12=int(input("weight w12="))
        w21=int(input("Weight w21="))
        w22=int(input("weight w22="))
        v1=int(input("weight v1="))
        v2=int(input("weight v2="))
        theta=int(input("theta="))

print("McCulloch-Pitts Net for XOR function")
print("Weights of Neuron Z1")
print(w11)
print(w21)
print("weights of Neuron Z2")
print(w12)
print(w22)
print("weights of Neuron Y")
print(v1)
print(v2)
print("Threshold value")
print(theta)

# ABOUT THE CODE
# Practical 2b - XOR function using a two-layer McCulloch-Pitts network.
# User enters weights w11, w12, w21, w22 (hidden neurons Z1, Z2), v1, v2 (output
# neuron Y) and a threshold theta. The program repeats until the output equals
# the XOR truth table [0, 1, 1, 0].
# Working input: w11=1, w12=-1, w21=-1, w22=1, v1=1, v2=1, theta=1
