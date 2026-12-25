import matplotlib.pyplot as plt
import numpy as np
y=([2,5,1,10])
plt.plot( y,c='r',linewidth='20.5')
plt.show()
y1=([2,5,1,10])
y2=([3,4,1,9])
plt.plot(y1,linewidth='10.2')
plt.plot(y2)
plt.show()

#matplotlive label and tital
x=([20,25,30,35,40,45,50])
y=([100,200,300,400,500,600,700])
plt.title("sport watch data")
plt.xlabel("average values")
plt.ylabel("count values")
plt.show()
x=([20,25,30,35,40,45,50])
y=([100,200,300,400,500,600,700])
font1={'family':'serif','color':'blue','size':20}
font2={'family':'serif','color':'red','size':10}
plt.title("sport watch data",fontdict=font1)
plt.xlabel("average values",fontdict=font2)
plt.ylabel("count values",fontdict=font2)
plt.show()
