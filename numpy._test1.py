#copy or view method in  numpy array
import numpy as np
arr=np.array([1,2,3,4,5,6,7])
newarr=arr.copy()
arr[0]=46
print(arr)
print(newarr)
#viwe in numpy array
import numpy as np
arr=np.array([1,2,3,4,5,6,7])
newarr=arr.view()
arr[0]=46
print(arr)
print(newarr)
#advnce operation with business example
import numpy as np
import matplotlib.pyplot as plt
sales_data=np.array([[1,120, 150, 180, 200],
    [2,100, 130, 160, 190],
    [3,90, 140, 155, 180],
    [4,110, 125, 175, 195],
    [5,130, 145, 165, 205]
])
print("=== zomato sealse data===")
print("shapr of array:",sales_data.shape)
print("\n first three salse data :",sales_data[:3])
print("\n salse data :",sales_data[:,1:])

#total seles data per year
print(np.sum(sales_data))
print(np.sum(sales_data,axis=0))#colunm vies data ko add karne me 
print(np.sum(sales_data,axis=1))#row vies data ko add karne me
print(np.sum(sales_data[:,1:],axis=0))#if we arr want to remove first row then we use it
min_sales=np.min(sales_data[:,1:],axis=1)#give min sales data from each array
print(min_sales)
max_sales=np.max(sales_data[:,1:],axis=0)#give min sales data from each array
print(max_sales)
#give average of a given sales data
avg_sales=np.mean(sales_data[:,1:],axis=1)
print(avg_sales)
cumsum=np.cumsum(sales_data[:,1:],axis=1)
print(cumsum)
#converting a data into a graf using matplolive
plt.figure(figsize=(8,6)) 
plt.plot(np.mean(cumsum,axis=0))
plt.title("average cumulative sales across all salse data")
plt.xlabel("years")
plt.ylabel("sales")
plt.grid(True)
plt.show()
#vector addition sum multiplication
v1=np.array([1,2,3,4,5,6])
v2=np.array([1,2,3,4,5,6])
print("sum of vector:",v1+v2)
print("multiple of vector:",v1*v2)
print("dot of vector:",np.dot(v1,v2))


#string operation in array numpy
str_type=np.array(["karan","pramanshu","prachi","sachin"])
vectorized_upper=np.vectorize(str.upper)
print(vectorized_upper(str_type))


