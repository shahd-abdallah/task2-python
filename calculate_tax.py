def calculate_tax(gross_salary):
    if gross_salary > 7000:
        tax_percentage = 0.15
    elif gross_salary >= 3000 :
        tax_percentage = 0.10
    else :
        tax_percentage = 0.0
    return (gross_salary * tax_percentage)
print(calculate_tax(8000))