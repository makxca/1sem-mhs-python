import numpy as np

class FileWriterMixin:
    def save_to_file(self, filename):
        with open(filename, 'w') as f:
            f.write(str(self))

class Matrix(FileWriterMixin):
    def __init__(self, low=0, high=10, size=(10, 10), data=None):
        if data is not None:
            self.matrix = np.asarray(data)
        else:
            self.matrix = np.random.randint(low, high, size)
    
    def __add__(self, other):
        return Matrix(data=(self.matrix + other.matrix))
    
    def __mul__(self, other):
        return Matrix(data=(self.matrix * other.matrix))
    
    def __matmul__(self, other):
        if self.matrix.shape[1] != other.matrix.shape[0]:
            raise ValueError("Matrices have incompatible dimensions")
        
        return Matrix(data=(self.matrix @ other.matrix))
    
    def __str__(self):
        return str(self.matrix)

if (__name__ == "__main__"):
    np.random.seed(0)
    m1 = Matrix()
    m2 = Matrix()
    sum = m1 + m2
    mul = m1 * m2
    matmul = m1 @ m2

    with open("matrix+.txt", "w") as f:
        f.write(str(sum))
        f.write("\n")
        f.close()
    with open("matrix*.txt", "w") as f:
        f.write(str(mul))
        f.write("\n")
        f.close()
    with open("matrix@.txt", "w") as f:
        f.write(str(matmul))
        f.write("\n")
        f.close()
