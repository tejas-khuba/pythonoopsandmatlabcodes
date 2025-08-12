import numpy as np
A=np.matrix([[1,2,-1],[2,1,4],[3,3,4]])
B=np.matrix([[1],[2],[1]])
AB=np.concatenate((A,B),axis=1)
rA=np.linalg.matrix_rank(A)
rAb=np.linalg.matrix_rank(AB)
n=A.shape[1]
if rA==rAb:
    if rA==n:
        print("The system has a unique solution: ")
        print(np.linalg.solve(A,B))
    else:
        print("The system has infinite solutions")
else:
    print("The system of equations is inconsistent")
     