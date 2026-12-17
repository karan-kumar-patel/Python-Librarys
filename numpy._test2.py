<<<<<<< HEAD
import numpy as np
import matplotlib.pyplot as plt
arr1=np.array([[1,2,3],[4,5,6]])
arr2=np.random.rand(3,3)
arr3=np.zeros((4,4))
np.save('arr1.npy',arr1)
np.save('arr2.npy',arr2)
np.save('arr3.npy',arr3)
loded_arr1=np.load('arr1.npy')
print(loded_arr1)
loded_arr2=np.load('arr2.npy')
print(loded_arr2)
loded_arr3=np.load('arr3.npy')
print(loded_arr3)
#ITERATING IN ARRAY USING nditer()
arr=np.array([[1,2],[3,4],[5,6],[7,8]])
for x in np.nditer(arr):
    print(x)

arr=np.array([[1,2],[3,4],[5,6],[7,8]])
for ind,x in np.ndenumerate(arr):
    print(ind,x)    

#joining array using stack funtion
a=np.array([1,2,3])
b=np.array([4,5,6])
resul=np.stack((a,b))
print("stack:",resul)

a=np.array([1,2,3])
b=np.array([4,5,6])
resul=np.stack((a,b),axis=0)
print(" column vise stack:",resul)

resul=np.stack((a,b),axis=1)
print(" row vise stack:",resul)# we can use it when array size is same

#staking along rows

a=np.array([1,2,3])
b=np.array([4,5,6])
resul=np.hstack((a,b))
print(resul)

#column vise staging
a=np.array([1,2,3])
b=np.array([4,5,6])
resul=np.vstack((a,b))
print(resul)
# stacking along the hights
a=np.array([1,2,3])
b=np.array([4,5,6])
resul=np.dstack((a,b))
print(resul)
=======
import numpy as np
import matplotlib.pyplot as plt
arr1=np.array([[1,2,3],[4,5,6]])
arr2=np.random.rand(3,3)
arr3=np.zeros((4,4))
np.save('arr1.npy',arr1)
np.save('arr2.npy',arr2)
np.save('arr3.npy',arr3)
loded_arr1=np.load('arr1.npy')
print(loded_arr1)
loded_arr2=np.load('arr2.npy')
print(loded_arr2)
loded_arr3=np.load('arr3.npy')
print(loded_arr3)
>>>>>>> 17dec92843de9c1013cc98930cb4dce7cdef9978
