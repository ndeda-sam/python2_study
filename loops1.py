fruits = ["apple", "banana", "cherry"]

for fruit in fruits :
    print ('hello')
    
    for i in fruits :
        print (i)



# display hello 100 times 
# range()-create a sequence of numbers 
# numbers=list(range(1, 101))
# print(numbers)
# for i in numbers:
    # print(i)

# attempts  = list(range(1, 4))
# [1,2,3]     
# for i in attempts:
    # pin=input ("Enter your pin: ")

# diplay even  numbers 10 to 50  a list
lst1 = list(range(10, 51,))
even_numbers = []

for i in lst1: 
     if i % 2 == 0:
          print(i)
          even_numbers.append (i) 
          print(even_numbers)

# Display odd numbers 1 to 50 a list
lst2 = list(range(1, 51))

for i in lst2:
     if i % 2 != 0:
            
            print(i)
# store in a list numbers divisible by 5 and 7 from alist of numbers between 1 to 100
lst3 = list(range(1, 101))
divisible_by_5_and_7 = []

for i in lst3:
     if i % 5 == 0 and i % 7 == 0:
          divisible_by_5_and_7.append(i)

print(divisible_by_5_and_7)
# variables 
# datatypes
# data structures 
# conditional statements 
# loops
# inbuilt functions