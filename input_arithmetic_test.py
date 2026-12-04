# Level 1

first_name = input("What is your first name? ")
last_name = input("What is your surname? ")
print("My name is", first_name, last_name)

value1 = int(input("Enter a number: "))
value2 = int(input("Enter a second number: "))
add_value = value1 + value2
print(add_value)

age = int(input("How old are you? "))
age_in_5_years = age + 5
print("In 5 years i'll be", age_in_5_years)

value1 = int(input("Enter first number: "))
value2 = int(input("Enter another number: "))
difference = value1 - value2
print("The difference when value2 is subtracted from value1 is", difference)

book_price = float(input("One exercise book cost how much? "))
book_quantity = int(input("How many exercise books did you purchase? "))
total_spent = book_quantity * book_price
print("The cost of", book_quantity, "exercise books is", total_spent)


# Level 2

first_value = int(input("Enter a random number: "))
second_value = int(input("Enter another number: "))
sum = first_value + second_value
difference = second_value - first_value
product = first_value * second_value
quotient = second_value / first_value
print("Sum:", sum, "\nDifference:", difference,"\nProduct:", product, "\nQuotient:", quotient)

value = int(input("Please enter a number: "))
value_squared = value ** 2
value_cube = value ** 3
print("Final answer is:", value_squared, "and", value_cube, "respectively.")

monthly_income = float(input("What is your monthly income? "))
monthly_expense = float(input("What is the monthly expense of your household? "))
balance = monthly_income - monthly_expense
print("Balance:", balance)

total_students = int(input("Enter the number of students in your school: "))
class_capacity = int(input("How many students can a classroom accomodate? "))
classrooms_needed = total_students // class_capacity
if total_students % class_capacity != 0:
    classrooms_needed += 1
print("A total of", classrooms_needed,"classrooms is needed to accomodate", total_students)
remaining_students = total_students % class_capacity
print(remaining_students)

subjects = ["biology", "chemistry", "geography"]
biology = float(input("Enter your score: "))
chemistry = float(input("Enter your score: "))
geography = float(input("Enter your score: "))
scores = biology + chemistry + geography
avg_score = scores / len(subjects)
print(avg_score)


# Level 3

rice = float(input("Enter price of rice: "))
quantity_rice = float(input("How many kilogram of rice did you buy? "))
milk = float(input("Enter price of milk: "))
quantity_milk = float(input("How many kilogram of milk did you buy? "))
biscuit = float(input("Enter price of biscuit: "))
quantity_biscuit = float(input("How many carton of biscuit did you buy? "))
total_spent = (rice * quantity_rice) + (milk * quantity_milk) + (biscuit * quantity_biscuit)
print(total_spent)

monthly_salary = float(input("What is your monthly income? "))
annual_salary = monthly_salary * 12
print(annual_salary)
salary_increase = monthly_salary + (monthly_salary * (15 / 100))
print(salary_increase)
increase_amount = monthly_salary * (15 / 100)
print(increase_amount)

duration_min = int(input("Enter movie duration in minutes: "))
duration_hrs = duration_min // 60
remaining_min = duration_min % 60
print("Hours:", duration_hrs, "\nRemaining minutes:", remaining_min)

phone_price = float(input("Enter price of phone: "))
phone_discount_percent = int(input("At what discount did you get the phone? "))
discount_amount = (phone_discount_percent / 100) * phone_price
print(discount_amount)
price_after_discount = phone_price - discount_amount
print(price_after_discount)

a = int(input("Enter a first number: "))
b = float(input("Enter a second number: "))
c = int(input("Enter a third number: "))
d = float(input("Enter a fourth number: "))
z = ((a + b) * c - b) / d
print("Z =", z)
