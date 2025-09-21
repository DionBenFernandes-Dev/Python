a = 1
b = 2.6
c = 1 + 2j

# check types
print(a,"is of",type(a).__name__) # __name__ gives the name of the type without the class
print(b,"is of",type(b).__name__)
print(c,"is of",type(c).__name__)


user_num = input("Enter a number: ")
val = None
try:
    if "." in user_num:
        val = float(user_num)
    elif "j" in user_num or "J" in user_num:
        val = complex(user_num)
    else:
        val = int(user_num)
except ValueError:
    print("That's not a number!")

if val is not None:
    print(val, "is of", type(val).__name__)

