a = "A time for war and a time for peace."
print(a, type(a))

print(a[0])
print(a[11:14]) # prints from position/index 11 to 13
print(a[19:])
print(a[19:len(a)-1])
print(a[:13])
print(a[-6:-1])
print(a[:-10])



# Note:
# String indexing starts at 0
# Negative indexing starts from the end of the string
# The second index in slicing is not included