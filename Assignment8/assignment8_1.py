# Step 3: Import function and variable from the module
from assignment8_1_module import Display, PI
import sys

# Step 4: Call the imported function
Display()

# Step 5: Access the imported global variable
print("Value of PI : ", PI)

print(sys.modules.keys())