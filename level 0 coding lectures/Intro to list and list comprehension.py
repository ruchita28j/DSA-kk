# this is how we make list
"""arr = [1,2,3,4,5]
print(arr)"""

# element of different data type can be stored
arr = [3,"ruchi",True]
print(arr[0])
print(arr[1])
print(arr[2])

# Adding element in list 
arr.append(3)
arr.append(4)
print(arr)

# two method to add element in the list (append,extend)
arr2 = [5,6]
## append(x): adds x as ONE item at the end (a list stays a list inside)
arr.append(arr2)

## extend(list): adds each element of the list separately at the end
arr.extend(arr2)

## insert(i, x): adds x at index i and shifts the rest to the right
arr.insert(2,10)

## reverse(): reverses the original list itself (returns None)
arr.reverse()

## pop(): removes and returns the last element; pop(i) does it at index i
arr.pop()

## remove(x): deletes the first occurrence of value x (error if x is not found)
arr.append(6)
print(arr)
arr.remove(6)
print(arr) 

# 1. Print all elements using a for loop
numbers = [10, 20, 30, 40, 50]
for num in numbers:
    print(num)
 
# 2. Find the sum of list elements
total = 0
for num in numbers:
    total = total + num
print("Sum:", total)
 
# 3. Find even numbers using a for loop
numbers = [1, 2, 3, 4, 5, 6]
print("Even numbers:")
for num in numbers:
    if num % 2 == 0:
        print(num)
 
# 4. List comprehension: squares of numbers
squares = [num * num for num in range(1, 6)]
print("Squares:", squares)
 
# 5. List comprehension: even numbers
even = [num for num in numbers if num % 2 == 0]
print("Even numbers using comprehension:", even)
 
# 6. List comprehension: double each number
double = [num * 2 for num in numbers]
print("Doubles:", double)
 
# 7. List comprehension: numbers greater than 10
values = [5, 12, 8, 20, 15]
result = [num for num in values if num > 10]
print("Numbers greater than 10:", result)
 
# 8. List comprehension: uppercase names
names = ["rahul", "amit", "riya"]
uppercase = [name.upper() for name in names]
print("Uppercase names:", uppercase)
 
# 9. List comprehension: odd numbers from 1 to 10
odd = [num for num in range(1, 11) if num % 2 != 0]
print("Odd numbers:", odd)
 
# 10. List comprehension: cubes of numbers
cubes = [num ** 3 for num in range(1, 6)]
print("Cubes:", cubes)