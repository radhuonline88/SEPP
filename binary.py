import time
import numpy as  np
import matplotlib.pyplot as plt

def bubblesort(a):
    for i in range(0,len(a)-1):
        for j in range (len(a)-1):
            if (a[j]>a[j+1]):
                temp=a[j]
                a[j]=a[j+1]
                a[j+1]=temp
        return a
elements=list()
plt.xlabel('list length')
plt.ylabel('time complexity')
times=list()
for i in range(1,10):
    start=time.time()
    a-np.random.randint(0,1000*i,1000*i)
    bubblesort(a)
    end=time.time()
    print(len(a),"elements sorted by bubble sort in",end-start,"s")
    
                
        
   