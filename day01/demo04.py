import math
import os
from datetime import datetime

print(f"PI : {math.pi}")

num = 2
print(f"sqrt(2): {math.sqrt(num)}")

print("OS =", os.environ["OS"])
print("NUMBER_OF_PROCESSORS =", os.environ["NUMBER_OF_PROCESSORS"])

print("Current Date & Time:", datetime.now())