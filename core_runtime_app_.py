from calculate_bonus import calculate_bonus
from calculate_tax import calculate_tax
def main_hr_app():
    print("corporate payroll system")
    emp_name = input("Enter your name: ")
    department = input("Enter you depertmant: ")
    base_salary = float(input("Enter your salary(EGP): "))
    rating = int(input("Enter your performance rating(1_5): "))


 #check data :
    if rating < 1 or rating > 5 or base_salary < 0:
        print("invalid data , check your inputs ")
    else :
     bonus = calculate_bonus(base_salary , rating)
     gross_salary = base_salary + bonus
     tax = calculate_tax(gross_salary)
     net_salary = gross_salary - tax 

 #profile summary:
    print("=" * 50 )
    print(f"Payroll Statment For {emp_name}")
    print("=" * 50)
    print(f"YOUR DEPARTMENT IS {department}")
    print(f"THE SALARY IS {base_salary:.2F}EGP")
    print(f"BONUS :{bonus:.2f}")
    print(f"TAX DEDUCTION : {tax:.2f}EGP")
    print(f"NET SALARY IS {net_salary:.2f}EGP")
    print("=" * 50)
#TRIGGER PROGRAM RUN:
main_hr_app()  