#cal bonus
def calculate_bonus(base_salary , performance_rating):
    if performance_rating == 5:
        bonus_percentage = 0.20 
    elif performance_rating >= 3:
        bonus_percentage = 0.10
    else:
        bonus_percentage = 0.0
    return  (base_salary * bonus_percentage) #bonus amount only
print (calculate_bonus(1000 , 5))
#to return salary+bonus:
# return base_salary +(base_salary*bonus_percentage)
#print(calculate_bonus(1000,5)) equal 1200