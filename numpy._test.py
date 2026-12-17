<<<<<<< HEAD
import numpy as np
arr=np.array([1,2,3,4,5]) 
print(arr)
a1=np.array([[1,2,3,],
            [4,5,6]])
print(a1)
#diffrence bitween python list vs array list
py_list=[2,3,4]
print("list multi:",py_list*2)
np_array=np.array([2,3,4])#array list
print("list multi:",np_array*2)
# """import time 
# start=time.time()
# l=[i*2 for i in range(100000)]
# print("\n list operation time:",time.time())-start()
# start=time.time()
# np_array=np.array(10000)*2
# print("\n array operation",time.time())-start()"""
zero=np.zeros((3,4))
print("zeros array:\n",zero)
ones=np.ones((2,3))
print("ones array:\n",ones)
full=np.full((2,2),5)
print("full array:\n",full)
random=np.random.random((2,3))
print("random array:\n",random)
sequence=np.array(range(0,12,2))
print("sequence array:\n",sequence)

#tensor in numpy is tha multiple number of matrix
"""tensor=np.array([[[1,2,3],[4,5,6]],[[7,8],[9,10]]])
print("tensor array:\n",tensor)"""
#properties of numpy array
arr=np.array([[1,2,3],
              [4,5,6]])
print("shape:",arr.shape)
print("dimention:",arr.ndim)
print("size:",arr.size)
print("data type:",arr.dtype)
 #dispend array
ar=np.arange(12)#arrange keyword is used o the count numbers(in ranges)
print("original array:",ar)
respend=ar.reshape((3,4))#reshape idsused for convert the oringinal arrays into dimention forms
print("\n respend array",respend)

#flattened array
flattend=respend.flatten()# dimention into flattent
print("flattend:",flattend)

#revel array
revel=respend.ravel()
print("\n revel array:",revel)
#transpose matrix
transpose=respend.T
print("\n transpose array",transpose)
#sorting in numpy
unsorted = np.array ([11,2,443,4,5,32,5,4,435,5,35,3,53,5])
print ("sorted array:", np.sort (unsorted))
arr = np.array ([[3,1],(1,2),[2,3]])
print ("sorted 2D array by column",np.sort(arr,axis=0))
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
arr=np.array([1,2,3,4,5,6,7,8])
condition=np.where(arr>5)
print("condition:",condition)
combined =np.concatenate((arr1,arr2))#concatenatio arrays ko add karta ha 
print(combined)
a = np.array([1,2,3])
b =np.array([4,5,6])
c = np.array([7,8,9])
print("compatibility shapes:",a.shape == b.shape)#np.where condition ye if else condition ki tarah work karti ha
arr = np.array([1,2,3,4,5])
deleted = np.delete(arr,2)#(arr,index)
print("array after delation:", deleted)
#slicing in numpy array
#slicing for 1-d array
ar=np.array([1,2,3,4,5,6,7,8,9,10])
print("besic slicing :",ar[2:7])#in numpy we use a (start,stop,step)
print("besic slicing :",ar[1:8:2])
print("besic slicing :",ar[-3])

#for 2-d array slicing
a=np.array([[1,2],
            [3,4],
            [5,6]])
print("specific element:",a[1:2])#in 2d 
print("specific element:",a[:2])
print("specific element:",a[1:])
#filter in numpy
num=np.array([1,2,3,4,5,6,7,8,9,10])
even_numer=num[num%2==0]
print("even numers:",even_numer)
#filter with mask in numpy
n=np.array([1,2,3,4,5,6,7,8,9,10])
mask=n>5
print("numers greaterden 5",n[mask])
mask=n<5
print("numers lessdhen 5",n[mask])
#data type in numpy array
import numpy as np
arr=np.array([1,2,3,4])
print("array dat type:",arr.dtype)
 #string data type 
fruts=np.array(["apple","banana","orange","pineapple"])
print("srting data type in numpy:",fruts.dtype)
#creating array with defing Defining data
import numpy as np
arr=np.array([1,2,3,4],dtype='S')
print(arr)
print(arr.dtype)
arr=np.array([1,2,3,4],dtype='i4')
print(arr)
print(arr.dtype)
#converting data types
arr=np.array([1.1,2.6,2.65,6.87])
newarr=arr.astype('i')
print(newarr)
print(newarr.dtype)
arr=np.array([1.1,2.6,2.65,6.87])
newarr=arr.astype(int)
print(newarr.dtype)
arr=np.array([1.1,2.6,2.65,6.87])
newarr=arr.astype(bool)
print(newarr)
print(newarr.dtype)

=======
import numpy as np
arr=np.array([1,2,3,4,5]) 
print(arr)
a1=np.array([[1,2,3,],
            [4,5,6]])
print(a1)
#diffrence bitween python list vs array list
py_list=[2,3,4]
print("list multi:",py_list*2)
np_array=np.array([2,3,4])#array list
print("list multi:",np_array*2)
"""import time 
start=time.time()
l=[i*2 for i in range(100000)]
print("\n list operation time:",time.time())-start()
start=time.time()
np_array=np.array(10000)*2
print("\n array operation",time.time())-start()"""
zero=np.zeros((3,4))
print("zeros array:\n",zero)
ones=np.ones((2,3))
print("ones array:\n",ones)
full=np.full((2,2),5)
print("full array:\n",full)
random=np.random.random((2,3))
print("random array:\n",random)
sequence=np.array(range(0,12,2))
print("sequence array:\n",sequence)

#tensor in numpy is tha multiple numer of matrix
"""tensor=np.array([[[1,2,3],[4,5,6]],[[7,8],[9,10]]])
print("tensor array:\n",tensor)"""
#properties of numpy array
arr=np.array([[1,2,3],
              [4,5,6]])
print("shape:",arr.shape)
print("dimention:",arr.ndim)
print("size:",arr.size)
print("data type:",arr.dtype)
print("shape:",arr.shape)
 #dispend array
ar=np.arange(12)
print("original array:",ar)
respend=ar.reshape((3,4))
print("\n respend array",respend)

#flattened array
flattend=respend.flatten()
print("flattend:",flattend)

#revel array
revel=respend.ravel()
print("\n revel array:",revel)
#transpose matrix
transpose=respend.T
print("\n transpose array",transpose)
#sorting in numpy
unsorted = np.array ([11,2,443,4,5,32,5,4,435,5,35,3,53,5])
print ("sorted array:", np.sort (unsorted))
arr = np.array ([[3,1],(1,2),[2,3]])
print ("sorted 2D array by column",np.sort(arr,axis=0))
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
combined =np.concatenate((arr1,arr2))#concatenatio arrays ko add karta ha 
print(combined)
a = np.array([1,2,3])
b =np.array([4,5,6])
c = np.array([7,8,9])
print("compatibility shapes",a.shape == b.shape)#np.where condition ye if else condition ki tarah work karti ha
arr = np.array([1,2,3,4,5])
deleted = np.delete(arr,2)
print("array after delation", deleted)
#slicing in numpy array
#slicing for 1-d array
ar=np.array([1,2,3,4,5,6,7,8,9,10])
print("besic slicing :",ar[2:7])#in numpy we use a (start,stop,step)
print("besic slicing :",ar[1:8:2])
print("besic slicing :",ar[-3])

#for 2-d array slicing
a=np.array([[1,2],
            [3,4],
            [5,6]])
print("specific element:",a[1:2])#in 2d 
print("specific element:",a[:2])
print("specific element:",a[1:])
#filter in numpy
num=np.array([1,2,3,4,5,6,7,8,9,10])
even_numer=num[num%2==0]
print("even numers:",even_numer)
#filter with mask in numpy
n=np.array([1,2,3,4,5,6,7,8,9,10])
mask=n>5
print("numers greaterden 5",n[mask])
mask=n<5
print("numers lessdhen 5",n[mask])
#data type in numpy array
import numpy as np
arr=np.array([1,2,3,4])
print("array dat type:",arr.dtype)
 #string data type 
fruts=np.array(["apple","banana","orange","pineapple"])
print("srting data type in numpy:",fruts.dtype)
#creating array with defing Defining data
import numpy as np
arr=np.array([1,2,3,4],dtype='S')
print(arr)
print(arr.dtype)
arr=np.array([1,2,3,4],dtype='i4')
print(arr)
print(arr.dtype)
#converting data types
arr=np.array([1.1,2.6,2.65,6.87])
newarr=arr.astype('i')
print(newarr)
print(newarr.dtype)
arr=np.array([1.1,2.6,2.65,6.87])
newarr=arr.astype(int)
print(newarr.dtype)
arr=np.array([1.1,2.6,2.65,6.87])
newarr=arr.astype(bool)
print(newarr)
print(newarr.dtype)

>>>>>>> 17dec92843de9c1013cc98930cb4dce7cdef9978
