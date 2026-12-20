import numpy as np

data = np.array([
    [10, 20, 30],
    [40, 50, 60]
], dtype=np.int32)

print(data.ndim)
print(data.shape)
print(data.dtype)
print(data.size)
print(data.itemsize)
print(data.nbytes)
print(data.T)
