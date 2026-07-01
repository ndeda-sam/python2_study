# write aprogram that takes users age as input
# if the age is 18 and above, print "You are eligible to drive"
# if they dont have drivers license you are not eligible to drive
# otherwise you are too youngto drive
age = input("Enter your age: ")
age = int(age)
if age >= 18:
    license = input("Do you have a driver's license? (yes/no): ")
    if license== "yes":
        print("You are eligible to drive.")
    else:
        print("You are not eligible to drive without a driver's license.")
else:
    print("You are too young to drive.") 


2.# Write a program that:
# = > Takes the user's credit score and annual income as input.
# =>If the credit score is above 700, check if the income is above 50,000:
# =>If both conditions are met, print "Loan approved."
# =>If only the credit score is high, print "Income requirement not met."
# =>If the credit score is below 700, print "Credit score too low."
credit_score = input("Enter your credit score: ")
credit_score = int(credit_score)
annual_income = input("Enter your annual income: ")
annual_income = int(annual_income)

if credit_score > 700:
    if annual_income > 50000:
        res = "Loan approved."
    else:
        res = "Income requirement not met."
else:
    res = "Credit score too low."

print(res)

# Write a program that:
# Takes a transaction amount and account type ("Standard" or "Premium") as input.
# If the account type is "Standard":
# Check if the amount is above 500:
# If it is, print "Transaction exceeds the limit for Standard accounts."
# If not, print "Transaction approved."
# If the account type is "Premium":
# Check if the amount is above 1,000:
# If it is, print "Transaction exceeds the limit for Premium accounts."
# If not, print "Transaction approved."
# Otherwise “Wrong account type”
transaction_amount = input("Enter the transaction amount: ")
transaction_amount = float(transaction_amount)
account_type = input("Enter your account type (Standard/Premium): ")
if account_type == "Standard":
    if transaction_amount > 500:
        res = "Transaction exceeds the limit for Standard accounts."
    else:
        res = "Transaction approved."
elif account_type == "Premium":
    if transaction_amount > 1000:
        res = "Transaction exceeds the limit for Premium accounts."
    else:
        res = "Transaction approved."
else:
    res = "Wrong account type."

print(res)

# 1.Assume start_date = '2024-01-01' and end_date = '2024-12-31'. Write a conditional statement that checks:
# If start_date comes before end_date, print "Valid period",
# If start_date is after end_date, print "Invalid period".
# If both dates are the same, print "One-day period".
start_date = '2024-01-01'
end_date = '2024-12-31'
if start_date < end_date:
    print("Valid period")
elif start_date > end_date:
    print("Invalid period")
else:
    print("One-day period")