# 2. Comparison operators


value1 = int(input("Enter a number: "))
value2 = int(input("Enter another number: "))
print(value1 > value2)

value1 = int(input("Enter a number: "))
value2 = int(input("Enter another number: "))
print(value1 == value2)

value1 = int(input("Enter a number: "))
value2 = int(input("Enter another number: "))
print(value1 != value2)

age = int(input("How old are you? "))
print(age >= 18)

score = float(input("Enter your score: "))
print(score < 50)

laptop = float(input("How much did your laptop cost? "))
mouse = float(input("How much did your mouse cost? "))
print(laptop < mouse)

temperature = float(input("What is the temperature now? "))
print(temperature == 30)

number = int(input("Enter any number: "))
print(number <= 100)

name1 = input("What is your name? ")
name2 = input("What is your sister's name? ")
print(name1 == name2)

quantity = float(input("What quantity of rice did you buy? "))
print(quantity > 0)

score = float(input("What is your score? "))
pass_mark = int(input("What is the pass mark? "))
print(score >= pass_mark)

age = int(input("How old are you? "))
print(13 <= age <= 19)

balance = float(input("What is your bank balance? "))
min_withdrawal = float(input("What is your bank's minimum withdrawal? "))
print("Is balance enough for withdrawal?",balance >= min_withdrawal)

product1 = float(input("Enter the price of product 1: "))
product2 = float(input("Enter the price of product 2: "))
product3 = float(input("Enter the price of product 3: "))
if product1 < product2 and product1 < product3:
    print("First product is the cheapest")
else:
    print("First product is not the cheapest")

this_year = int(input("What year are we? "))
print(this_year > 2000)

number = int(input("Enter a number: "))
print(number % 2 == 0)

username = input("What is your username? ")
user_name = "HauwaS"
print(username == user_name)

student_score = float(input("What is your score? "))
print(0 <= student_score <= 100)

delivery_dist = float(input("What is the distance? "))
print(delivery_dist <= 25)

length1 = float(input("Enter the length of the first side: "))
length2 = float(input("Enter the length of the second side: "))
if length1 > length2:
    print("Length 1 is longer")
elif length2 > length1:
    print("Length 2 is longer")
else:
    print("Both length are equal")

biology = float(input("What did you score in Biology? "))
physics = float(input("What did you score in Physics? "))
chemistry = float(input("What did you score in Chemistry? "))
if biology >= 40 and physics >= 40 and chemistry >= 40:
    print("All three subjects are atleast 40")
else:
    print("One or more subject are below 40")

age = int(input("How old are you? "))
if age >= 18:
    print("You're an adult")
else:
    print("You're not an adult")

stock_quantity = int(input("What is the stock quantity? "))
reorder_level = int(input("What is the reorder level? "))
if stock_quantity < reorder_level:
    print("The stock is below the reorder level. Reorder needed.")
elif stock_quantity > reorder_level:
    print("The stock is above the reorder level")
else:
    print("The stock has reached the reorder level")

password_length = int(input("What is the length of your password"))
print(password_length >= 8)

target = float(input("What is your monthly target? "))
actual_sales = float(input("What is your actual sales? "))
if actual_sales == target:
    print("Your target was met")
else:
    print("Your target was not met")

year1 = int(input("Enter a year: "))
year2 = int(input("Enter another year: "))
if year1 < year2:
    print("Year1 is earlier")
else:
    print("Year2 is earlier")

length1 = int(input("What is the length of the first rectangle? "))
width1 = int(input("What is the width of the first rectangle? "))
length2 = int(input("What is the length of the second rectangle? "))
width2 = int(input("What is the width of the second rectangle? "))
area1 = length1 * width1
area2 = length2 * width2
if area1 > area2:
    print("The first rectangle has a larger area")
elif area1 < area2:
    print("The second rectangle has a larger area")
else:
    print("The surface area of the both rectangle are equal")

grade = float(input("Enter your score: "))
if grade >= 70:
    print("Grade: A")
elif grade >= 60:
    print("Grade: B")
else:
    print("Grade: C")

loan_amount = int(input("How much do you want to borrow? "))
approved_limit = int(input("What is your loan limit? "))
if loan_amount <= approved_limit:
    print("The requested amount is within the limit")
else:
    print("The requested amount is not within the limit")
    
item1 = float(input("What is the price of the first item? "))
item2 = float(input("What is the price of the second item? "))
item3 = float(input("What is the price of the third item? "))
item4 = float(input("What is the price of the fourth item? "))
budget = float(input("What is your budget? "))
if item1 < budget and item2 < budget and item3 < budget and item4 < budget:
    print("All items are within the budget")
else:
    print("Atleast one or more items are not within the budget")
