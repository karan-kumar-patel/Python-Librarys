#matplotlib histograms 
import matplotlib.pyplot as plt
import numpy as np
y=np.random.normal(200,70,300)
print(y)
plt.hist(y)
plt.show()