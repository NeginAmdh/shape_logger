import numpy as np
from shape_logger import shape_logger


def test_2d_array():
    @shape_logger
    def dummy(x):
        return x

    arr = np.zeros((3, 4))
    result = dummy(arr)

    assert result.shape == (3, 4)


def test_3d_array():
    @shape_logger
    def dummy(x):
        return x

    arr = np.zeros((2, 3, 4))
    result = dummy(arr)

    assert result.shape == (2, 3, 4)


def test_multiple_inputs():
    @shape_logger
    def dummy(x, y):
        return x + y

    a = np.zeros((5, 5))
    b = np.zeros((5, 5))
    result = dummy(a, b)

    assert result.shape == (5, 5)