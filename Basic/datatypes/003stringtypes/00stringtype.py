a = "Hello, World!"
print(a, type(a))

b = 'Python is fun'
print(b, type(b))

c = """
    There is a time for everything,
    and a season for every activity under the heavens:
        a time to be born and a time to die,
        a time to plant and a time to uproot,
        a time to kill and a time to heal,
        a time to tear down and a time to build,
        a time to weep and a time to laugh,
        a time to mourn and a time to dance,
        a time to scatter stones and a time to gather them,
        a time to embrace and a time to refrain from embracing,
        a time to search and a time to give up,
        a time to keep and a time to throw away,
        a time to tear and a time to mend,
        a time to be silent and a time to speak,
        a time to love and a time to hate,
        a time for war and a time for peace.
    """
print(c, type(c))

# Strings are like arrays
d = "Hello, World!"
print(d[1])  # prints "e"
print(d[7:12])  # prints "World"
print(len(d))  # prints the length of the string
print(d.lower())  # prints the string in lowercase
print(d.upper())  # prints the string in uppercase
print(d.strip())  # prints the string without leading/trailing whitespace
print(d.replace("H", "J"))  # replaces "H" with "J"
print(d.split(","))  # splits the string into a list at each comma
print("World" in d)  # checks if "World" is in the string