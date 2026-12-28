# Tuple
#In tuple we use ()
#tuple is immutable ,we can not add delete ,append or extend once it is created

"""tuple = (28,"march",2007)
print(tuple)
print(type(tuple))
print(tuple[0 ])"""

"""tuple1 = (28,31)
tuple2 = (27,17)
print(tuple1+tuple2)"""

"""1)A tuple is an ordered collection, written with round brackets: t = (10, "ruchi", True)
2)It is immutable, so you can't add, remove or change elements after creating it.
3)It can store different data types and duplicate values.
4)Indexing and slicing work like a list: t[0], t[1:3]
5)A single-element tuple needs a comma: t = (5,). Without it, (5) is just an integer.
6)It has only two methods: count(x) (how many times x appears) and index(x) (first position of x).
7)Unpacking puts the values into separate variables: a, b, c = t
8)It is slightly faster and uses less memory than a list.
9)It can be a dictionary key if all its elements are immutable. A list can't.
10)A list inside a tuple can still be changed: t = (1, [2, 3]), then t[1].append(4) works."""

#Dictionary
"""1)A dictionary stores data as key: value pairs, written with curly brackets: d = {"name": "ruchi", "age": 19}
2)You get a value by its key, not by position: d["name"]
3)Keys must be unique. If you repeat a key, the last value wins.
4)Keys must be immutable (string, number, or a tuple of immutables). Values can be anything.
5)It is mutable, so you can add or update: d["city"] = "Pune"
6)It keeps the order in which you inserted items (Python 3.7+).
7)d["xyz"] gives a KeyError if the key is missing, but d.get("xyz") returns None.
8)keys() gives all keys, values() gives all values, items() gives both as pairs.
9)pop(key) removes that key and returns its value, popitem() removes the last inserted pair.
10)update() adds or changes many pairs at once: d.update({"age": 20, "branch": "AI&DS"})
11)Loop through it like this: for key, value in d.items():
12)Finding a value by key is very fast, even in a big dictionary."""

D = {"Name":"Ruchita","Age":19,"year":2007}
print(D)
print(type(D))
print(D.keys())
print(D.values())
print(D.items())