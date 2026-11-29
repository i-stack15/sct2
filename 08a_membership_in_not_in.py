# Packages to install: none (pure Python)

def overlapping(list1,list2):
    c=0
    d=0
    for i in list1:
        c+=1
    for i in list2:
        d+=1
    for i in range(0,c):
        for j in range(0,d):
            if(list1[i]==list2[j]):
                return 1
    return 0
list1=[1,2,3,4,5]
list2=[6,7,8,9]
if(overlapping(list1,list2)):
    print("overlapping")
else:
    print("not overlapping")

# ABOUT THE CODE
# Practical 8a - Membership operators (in, not in).
# The function overlapping() checks whether two lists share a common member
# without using the 'in' operator (it compares every element with every other
# using loops). For list1=[1,2,3,4,5] and list2=[6,7,8,9] it prints
# "not overlapping".
