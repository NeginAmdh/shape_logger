import numpy as np

def shape_logger(func):

    def wrapper(*args, **kwargs):

        
        for arg in args:
            if isinstance(arg, np.ndarray):
                print("Shape:", arg.shape)

        
        for value in kwargs.values():
            if isinstance(value, np.ndarray):
                print("Shape:", value.shape)

        return func(*args, **kwargs)

    return wrapper
