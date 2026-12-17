import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('price.csv')
df.plot()
plt.show()
df=pd.read_csv('price.csv')
df.plot(kind='scatter',x='Age',y='Price')
plt.show()
df['Price'].plot(kind='hist')
plt.show()
