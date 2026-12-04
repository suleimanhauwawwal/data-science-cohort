# Level 1

a = 25
b = 15
total = a + b
print("Total:", total)

total_amount = 150
expenses = 45
balance = total_amount - expenses
print("The balance remaining is", balance)

book_quantity = 6
amount_per_book = 800
total_amount_paid = book_quantity * amount_per_book
print("The total spent on 6 exercise books is", total_amount_paid)

dividend = 500
divisor = 25
quotient = dividend / divisor
print("The value gotten when the divisor divides the dividend is", quotient)

a = 10
b = 5
x = 3
y = 2
z = ((a + b) * x) / y
print(z)

# Level 2

dividend = 27
divisor = 4
remainder = dividend % divisor
print("The remainder gotten when the divisor divides the dividend is", remainder)

total_students = 47
class_capacity = 10
classrooms_needed = total_students // class_capacity
print("The number of classrooms needed to accomodate 40 students out of 47 students is", classrooms_needed)

k = 12
k1 = 5
k_squared = k ** 2
k_cube = k1 ** 3
print("The square of 12 is", k_squared, "and the cube of 5 is", k_cube)

rice = 5000
juice = 1200
biscuits = 800
total_spent = (rice * 3) + (juice * 4) + (biscuits * 2)
print("The total spent is", total_spent)

student_score = [65, 72, 80, 85, 98]
avg_score = sum(student_score) / len(student_score)
print("The student scored an average of", avg_score)


# Level 3

monthly_income = 150000
annual_income = monthly_income * 12
print(annual_income)
increment = 10 / 100
salary_increase = monthly_income + (monthly_income * increment)
print("Monthly salary after a 10% increase is", salary_increase)

duration_min = 185
duration_hrs = duration_min // 60
remaining_min = duration_min % 60
print("Hours:", duration_hrs, "\nMinutes:", remaining_min)

laptop_price = 450000
discount = 15 / 100
discount_amount = laptop_price * discount
print(discount_amount)
price_after_discount = laptop_price - (laptop_price * discount)
print("The price of laptop after discount is applied is", price_after_discount)

length = 25
width = 12
area_of_rectangle = length * width
print("Area:", area_of_rectangle)
perimeter = 2 * (length + width)
print("Perimeter:", perimeter)

a = 20
b = 6
c = 4
d = 2
z = ((a + b) * c - b) / d
print(z)

total_student = 35
classroom_capacity = 10
classrooms_needed = total_student // classroom_capacity
if total_student % classroom_capacity != 0:
    classrooms_needed += 1
print("Classroom needed to accomodate 35 students is", classrooms_needed)
