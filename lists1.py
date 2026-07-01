fruits=["Mangoes", "Oranges", "Apple",'lemon']
print(fruits[2])
print(fruits[1:3])
print(type(fruits))
# update 
fruits[1:3] = ["Banana", "Grapes"]
print(fruits)
fruits.append("Pineapple")
fruits.insert (1,"Watermelon")

# membership is checking if an item is in a list or not



days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
print(days_of_week[3])
print(days_of_week[1:5])
days_of_week.append("January")
days_of_week.insert(3,"december")
days_of_week = [day.replace("Sunday", "Sun") for day in days_of_week] # Replace "Sunday" with "Sun"
print(days_of_week)


