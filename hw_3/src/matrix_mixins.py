import numpy as np
from pathlib import Path

class FileWriterMixin:
    def save_to_file(self, filename):
        with open(filename, 'w') as f:
            f.write(str(self))

class PrettyPrintMixin:
    def __str__(self):
        if hasattr(self, '_data'):
            return str(self._data)
        return super().__str__()
    
class PropertyAccessMixin:
    @property
    def data(self):
        return self._data
    
    @data.setter
    def data(self, value):
        self._data = np.asarray(value)
    
    @property
    def shape(self):
        return self._data.shape
    
    @property
    def size(self):
        return self._data.size

class Matrix(np.lib.mixins.NDArrayOperatorsMixin, FileWriterMixin, PrettyPrintMixin, PropertyAccessMixin):
    def __init__(self, data=None, low=0, high=10, size=(10, 10)):
        if data is not None:
            self._data = np.asarray(data)
        else:
            self._data = np.random.randint(low, high, size)
    
    def __array__(self):
        return self._data
    
    def __array_ufunc__(self, ufunc, method, *inputs, **kwargs):
        args = []
        for arg in inputs:
            if isinstance(arg, Matrix):
                args.append(arg._data)
            else:
                args.append(arg)
        
        outputs = kwargs.pop('out', None)
        if outputs:
            out_args = []
            for o in outputs:
                if isinstance(o, Matrix):
                    out_args.append(o._data)
                else:
                    out_args.append(o)
            kwargs['out'] = tuple(out_args)
        else:
            out_args = None
        
        result = getattr(ufunc, method)(*args, **kwargs)
        
        if type(result) is tuple:
            return tuple(Matrix(r) if isinstance(r, np.ndarray) else r for r in result)
        elif method == 'at':
            return None
        elif isinstance(result, np.ndarray):
            return Matrix(result)
        else:
            return result
    
if __name__ == "__main__":
    np.random.seed(0)
    artifacts_dir = Path("artifacts/2")
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    
    m1 = Matrix()
    m2 = Matrix()
    
    result_add = m1 + m2
    result_add.save_to_file(artifacts_dir / "matrix+.txt")
    
    result_mul = m1 * m2
    result_mul.save_to_file(artifacts_dir / "matrix*.txt")
    
    result_matmul = m1 @ m2
    result_matmul.save_to_file(artifacts_dir / "matrix@.txt")
    
    result_sub = m1 - m2
    result_sub.save_to_file(artifacts_dir / "matrix-.txt")
    
    result_div = m1 / (m2 + 1)
    result_div.save_to_file(artifacts_dir / "matrix_div.txt")
    
    result_pow = m1 ** 2
    result_pow.save_to_file(artifacts_dir / "matrix_pow.txt")
    
    result_neg = -m1
    result_neg.save_to_file(artifacts_dir / "matrix_neg.txt")
    
    result_gt = m1 > 5
    result_gt.save_to_file(artifacts_dir / "matrix_gt.txt")
    
    try:
        m_small = Matrix(data=[[1, 2], [3, 4]])
        m_large = Matrix(data=[[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        result = m_small @ m_large
    except ValueError as e:
        print(f"Демо: исключение при несовместимых размерностях: {e}")
    
    try:
        m_small = Matrix(data=[[1, 2, 3], [4, 5, 6]])
        m_large = Matrix(data=[[1, 2], [3, 4]])
        result = m_small @ m_large
    except ValueError as e:
        print(f"Демо: исключение при несовместимых размерностях: {e}")
