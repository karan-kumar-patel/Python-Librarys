import matplotlib.pyplot as plt
import numpy as np
x=np.array([2,4,10])
y=np.array([1,6,2])
plt.title("markers check in matplotlib")
plt.plot(x,y,'_')
plt.show()
plt.plot(y,'o:r')
plt.show()
plt.plot(y,marker='o',ms=20,mec='y',mfc='hotpink')
plt.show()