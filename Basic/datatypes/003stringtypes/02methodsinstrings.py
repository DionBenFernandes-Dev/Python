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

#Center method
print(a.center(100,"*"))

#encode method
a_encode = a.encode()
print(a_encode, type(a_encode))

#translate method
translation_table = str.maketrans("aeiou", "11111")
translated_a = a.translate(translation_table)
print(translated_a)

txt = "Good night Sam!"
mydict = {109: 101, 83: 74, 97: 111, 111: None, 100: None, 110: None, 103: None, 104: None, 116: None}
print(txt.translate(mydict))
