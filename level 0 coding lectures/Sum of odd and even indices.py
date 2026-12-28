# Sum of odd and even indices means summetion of odd and even index .
# to sum up odd and even index we have to create a program
# index plurel form is indices

Numbers = [10,20,30,40,50,60]
even_indices = 0
odd_indices = 0 
for i in range(len(Numbers)):
    if i % 2 == 0:
        even_indices+= Numbers[i]
    else:
        odd_indices += Numbers[i]
print("Sum of even indices:",even_indices)
print("Sum of odd indices:",odd_indices)