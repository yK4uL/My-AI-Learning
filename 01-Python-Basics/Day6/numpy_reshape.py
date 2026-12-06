import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])

arr1=arr.reshape(2,3)
arr2=arr.reshape(3,2)

print(arr1)
print(arr1.shape)

print(arr2)
print(arr2.shape)