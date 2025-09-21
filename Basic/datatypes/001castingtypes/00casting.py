# Integer Type Casting
a = int(1)
print(a, type(a))

b = int(2.5)
print(b, type(b))

c = int("3")
print(c, type(c))


# Float Type Casting
d = float(1)
print(d, type(d))

e = float(2.5)
print(e, type(e))

f = float("3.5")
print(f, type(f))


# String Type Casting
g = str(1)
print(g, type(g))

h = str(2.5)
print(h, type(h))

i = str("Hello")
print(i, type(i))


# Boolean Type Casting
j = bool(1)
print(j, type(j))

k = bool(0)
print(k, type(k))

l = bool("Hello")
print(l, type(l))

m = bool("")
print(m, type(m))


# List type Casting
n = list((1, 2, 3)) # from tuple to list/array
print(n, type(n))

o = list("Hello") # from string to list/array
print(o, type(o))


# Tuple type Casting
p = tuple([1, 2, 3]) # from list/array to tuple
print(p, type(p))

q = tuple("Hello") # from string to tuple
print(q, type(q))


# Set type Casting
r = set((1, 2, 3)) # from tuple to set
print(r, type(r))

s = set([1, 2, 2, 3]) # from list/array to set
print(s, type(s)) # picks only unique elements

t = set("Hello") # from string to set
print(t, type(t)) # picks only unique characters


# Dictionary type Casting
u = dict([("name", "John"), ("age", 30)])
print(u, type(u))

v = dict((("name", "Jane"), ("age", 25)))
print(v, type(v))

w = dict(name="Doe", age=40)
print(w, type(w))