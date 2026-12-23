# Silent Overwriting

from math import *
from numpy import * # Silently overwrites math.sqrt with numpy.sqrt

# Both math and numpy have a sqrt() function

print(sqrt(25)) # 5.0
print(type(sqrt)) # <class 'numpy.ufunc'>