# Packages to install: pip install numpy

import numpy as np
x1=np.array([1,1,1,-1,1,-1,1,1,1])
x2=np.array([1,1,1,1,-1,1,1,1,1])
b=0
y=np.array([1,-1])

wtold=np.zeros((9,))
wtnew=np.zeros((9,))

wtnew=wtnew.astype(int)
wtold=wtold.astype(int)

bais=0
print("First input with target =1")
for i in range(0,9):
    wtold[i]=wtold[i]+x1[i]*y[0]
wtnew=wtold
b=b+y[0]
print("new wt =", wtnew)
print("Bias value",b)

print("Second input with target =-1")
for i in range(0,9):
    wtnew[i]=wtold[i]+x2[i]*y[1]
b=b+y[1]
print("new wt =", wtnew)
print("Bias value",b)

# ABOUT THE CODE
# Practical 3a - Hebb's rule.
# Classifies two 3x3 patterns: "I" (target +1) and "O" (target -1).
# Weights are updated as w_new = w_old + x*y and bias as b = b + y for each
# pattern. Final weights: [0 0 0 -2 2 -2 0 0 0], bias 0.
