import numpy as np
a = np.array([
    [10, 20, 30],
    [40, 50, 60]
], dtype=np.int32)

b = np.zeros_like(a)
print(b)
