# Write a program that displays a numbers 1 to 50 inside a list.
numbers=list(range(1, 51))
for i in numbers:
     print(i)

# From 1 above display the ones divisible by 7 or 5 inside a list.
lst1=list(range(1, 51))
print(lst1)
for i in lst1:
    if i % 7 == 0 and i % 5 == 0:
        print(i)

# Find sum and average of values in the range between 10 to 40.
lst2=list(range(10, 41))
sum = sum(lst2)
average= sum/ len(lst2)
print("Sum of values:", sum)
print("Average of values:", average)

# Put in a list the first 10 odd numbers between 10 to 50. 
lst3=list(range(10, 51))
odd_numbers = []
for i in lst3:
     if i % 2 != 0:
         odd_numbers.append(i)
         print(odd_numbers)



# write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.
# attempts = list(range(1, 11))
# for i in attempts:
    # number = int(input("Enter a number: "))



# write a program that counts and prints the number of even numbers between 1 and 50 using a for loop
lst4=list(range(1, 51))
even_count = 0
for i in lst4:
    if i % 2 == 0:
        even_count += 1
print("Number of even numbers:", even_count)

# ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]
# Display the total quantity of the 3 above.

ls1 = [("Jay", 20), ("Mo", 30), ("Mya", 32)]
total_quantity = 0
for name, quantity in ls1:
    total_quantity += quantity
print("Total quantity:", total_quantity)

