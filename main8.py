#matplotlib pic charts in py
import matplotlib.pyplot as plt
import numpy as np
y=np.array([34,56,12,32]) 
plt.title("pic detecter")
plt.pie(y)
plt.show()
y=np.array([34,56,12,32]) 
plt.title("pic detecter")
l=["apple","papaya","banana","mango"]
plt.pie(y,labels=l)
plt.show()
#stsrt ange ham de sakte ha  b usding a startangle parameter
y=np.array([34,56,12,32]) 
plt.title("pic detecter")
l=["apple","papaya","banana","mango"]
plt.pie(y,labels=l,startangle=90)
plt.show()
#agar ham chahte ha ki hamara ek explorer bahar ho jay to baha par ham explode parametaer ka use kar sakte ha
y=np.array([34,56,12,32]) 
plt.title("pic detecter")
l=["apple","papaya","banana","mango"]
div=[0.5,0,0.3,0]
plt.pie(y,labels=l,explode=div)
plt.show()
# for shadow we kan use shadow paramerter to  set it isse ham uski chaya bana sakte ha
#stsrt ange ham de sakte ha  b usding a startangle parameter
y=np.array([34,56,12,32]) 
plt.title("pic detecter")
l=["apple","papaya","banana","mango"]
d=[0,0,0.3,0]
plt.pie(y,labels=l,explode=d,shadow=True)
plt.show()
#ham pic ko apne se kuch colos bhi de sakte ha 
#stsrt ange ham de sakte ha  b usding a startangle parameter
y=np.array([34,56,12,32]) 
plt.title("pic detecter")
l=["apple","papaya","banana","mango"]
c=["yellow","black","green","pink"]
plt.pie(y,labels=l,colors=c)
plt.legend(title="four fruits")#add a list of explentain for each wedge (explan kareke liye ek list ban dega usme colors ki)
plt.show()