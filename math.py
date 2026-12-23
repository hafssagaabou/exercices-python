import numpy as np

# ===== Exercice 1 =====
mat = np.array([(1,0,4,8), (9,3,2,2), (5,10,-2,-5)])

print(mat[:, -1])
print(mat[1:3, 2:4])

# ===== Exercice 2 =====
print(np.max(mat, axis=1))
print(np.mean(mat, axis=0))

# ===== Exercice 3 =====
A = np.array([[2,1],[1,3]])
B = np.array([[1,2],[3,4]])

print(A @ B)
print(A * B)
print(np.linalg.det(A))
print(np.trace(A))
print(np.linalg.inv(A))

M = np.array([[2,1],[1,3]])
v = np.array([3,5])
print(np.linalg.solve(M, v))

# ===== Exercice 4 =====
A = np.array([[1,1,1],[1,2,2],[1,2,-3]])
print(np.linalg.det(A))

Ainv = np.linalg.inv(A)
print(Ainv)

B = np.array([3, 2, 1])
X = Ainv @ B
print(X)

print(np.linalg.solve(A, B))