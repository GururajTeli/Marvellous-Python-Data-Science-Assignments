# Step 1: Create a Python file (module)

# Function defined inside the module
def Display():
    print("Jay Ganesh...")

# Global variable defined inside the module
PI = 3.14

print("This line always runs...")
print("Value of __name__ is : ", __name__)

# Step 2: Use __name__ to execute Display() only when
# this file is run directly, not when imported
if __name__ == "__main__":
    Display()