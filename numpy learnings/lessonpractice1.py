import numpy as np
a=np.array([78, 85, 92, 67, 88])
print(a)
print(a.dtype)
print(a.ndim)
print(a.shape)
print(a.size)
print(a.nbytes)

b=np.array([
    [12, 14, 16],
    [18, 20, 22],
    [24, 26, 28]
], dtype=np.float32)

print("\n",b.ndim)
print(b.shape)
print(b.size)
print(b.nbytes)
# shape returns two nubers cuz it is a 2d array, which has both rows and columns

'''
  ex-3 predicted output
  2
  2,4
  8
  '''


