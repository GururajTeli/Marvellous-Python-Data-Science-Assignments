ba = bytearray([65, 66, 67])

# This is allowed beacuse bytearray is mutable, meaning they can be modified.
ba[0] = 97
print(ba)