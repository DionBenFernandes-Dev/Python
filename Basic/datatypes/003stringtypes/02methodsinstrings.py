# Different methods for strings

a = "a time for war and a time for peace."

# Case conversion methods
print(a.upper())  # Converts to uppercase
print(a.lower())  # Converts to lowercase
print(a.capitalize())  # Capitalizes the first letter
print(a.title())  # Capitalizes the first letter of each word

# Strip methods
b = "   Hello, World!   !!"
print(b.strip())  # Removes leading and trailing whitespace
print(b.lstrip())  # Removes leading whitespace
print(b.rstrip())  # Removes trailing whitespace
print(b.strip(" !"))  # Removes leading and trailing spaces and exclamation marks

#Replace method
print(a.replace("a", "one"))  # Replaces all occurrences of 'a' with 'one'
print(a.replace("time", "moment", 1))  # Replaces the first occurrence of 'time' with 'moment'

