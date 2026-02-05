import numpy as np
import numpy.linalg as alg

# Matrix power calculation example
M=np.array([
    [0.65, 0, 0.18, 0.17],
    [0.69, 0.12, 0.06, 0.13],
    [0.53, 0.14, 0.21, 0.12],
    [0.3, 0.6, 0.1, 0]])
print(alg.matrix_power(M,3))
