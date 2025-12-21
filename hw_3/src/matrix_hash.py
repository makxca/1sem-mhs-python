import numpy as np
from matrix import Matrix
from pathlib import Path

class HashMixin:
    def __hash__(self):
        """
        Считаем хеш так:
        1. приводим каждый элемент матрицы к строке
        2. суммируем байтовое представление каждого символа каждого элемента -> получаем число
        3. берем остаток от деления этого числа на 2**32
        """
        total = 0
        for element in self.matrix.flat:
            element_str = str(element)
            for char in element_str:
                total += ord(char)
        return total % (2**32)
    
class HashedMatrix(Matrix, HashMixin):
    pass

if __name__ == "__main__":
    artifacts_dir = Path("artifacts/3")
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    a = HashedMatrix(data=np.array([[0, 2], [1, 0]]))
    a.save_to_file(artifacts_dir / "A.txt")

    b = HashedMatrix(data=np.array([[1, 1], [1, 1]]))
    b.save_to_file(artifacts_dir / "B.txt")

    c = HashedMatrix(data=np.array([[1, 0], [1, 1]]))
    c.save_to_file(artifacts_dir / "C.txt")

    d = HashedMatrix(data=np.array([[1, 1], [1, 1]]))
    d.save_to_file(artifacts_dir / "D.txt")

    ab = a @ b
    ab.save_to_file(artifacts_dir / "AB.txt")

    cd = c @ d
    cd.save_to_file(artifacts_dir / "CD.txt")

    hab = hash(ab)
    hcd = hash(cd)
    hash_filename = artifacts_dir / "hash.txt"
    with open(hash_filename, 'w') as f:
        f.write(str(hab) + '\n' + str(hcd))
