lst = [10, 20, 30]
tpl = (10, 20, 30)

lst[0] = 100

# This line will raise an error because tuples are immutable, meaning they cannot be modified.
tpl[0] = 100
