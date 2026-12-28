Numbers = [1,2,3,4,5,6,7,8,9,10]
even_number = 0
odd_number = 0
for num in Numbers:
    if num % 2 == 0:
        even_number = even_number + num
    else:
        odd_number = odd_number + num
print("Sum of even numbers:",even_number)
print("Sum of odd numbers:",odd_number)