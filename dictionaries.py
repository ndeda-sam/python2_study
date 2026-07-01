# creation of a dictionary

person1={
    "name": "Alex",
    "age": 20,
    "location": "Kiambu",
    "height": 1.2,
    "occupation": "engineer"

}
print(person1)
print(person1["name"])
print(person1["occupation"])
print(person1["age"])

# strore your data in adictionary
person2={
    "name": "John", 
    "age": 30,
    "contact": "0723456789",
    "location": "Nairobi",
}
# display contact 
print(person2)
print(person2["contact"])

# update a value in a dictionary
person1["age"] = 30
person1["occupation"] = "doctor"
print(person1)
# add a new key-value pair to the dictionary
person1["email"] = "alex@example.com"
person1["gender"]="male"
print(person1)
# remove a key-value pair from the dictionary
person1.pop("height")
person1.pop("age")
print(person1)

# display methods in a dictionary
# keys
print(person1.keys())
# items

print(person1.items())

person3={
    "name": "Mike",
    "age": 25,
    "location": "nairobi",
    "skills": ["web development", "game development", "data analysis"],
    "employee_info":{'department': 'IT', 'position': 'Software Engineer', 'salary': 50000}
}
print(person3)
print(person3["skills"][1])
print(person3["employee_info"]["position"],)
print(person3["skills"][0])
print(person3["employee_info"]["department"])
