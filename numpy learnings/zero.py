import numpy as np

a = np.zeros(5)
print(a)

b = np.zeros((3, 4))
print(b)

c = np.zeros((2, 3), dtype=np.int32)
print(c)
print(c.dtype)

scores = np.zeros((1000, 5))
print(scores)

a = np.ones((3, 3))
print(a)