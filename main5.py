import matplotlib.pyplot as plt
import numpy as np
x=np.array([2,4,5,1,8,10,20])
y=np.array([100,95,96,79,50,30,120])
plt.title("car speed represntation")
plt.scatter(x,y,color='r')
plt.show()
x=np.array([2,4,5,1,8,10,20])
y=np.array([100,95,96,79,50,30,120])
colors=np.array([0,10,20,30,40,50,60])
plt.title("car speed represntation")
plt.scatter(x,y,c=colors,cmap='viridis')
plt.colorbar()

plt.show()