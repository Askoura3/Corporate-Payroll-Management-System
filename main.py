# The First Function : Calculating Bonus
def calculate_bonus(base_salary , performance_rating): 

    if performance_rating == 5 :        # 20% bonus on base salary
        bonus_amount = 0.2 * base_salary

        return bonus_amount
    
    elif performance_rating == 4 or performance_rating == 3 :      # 10% bonus on base salary
        bonus_amount = 0.1 * base_salary

        return bonus_amount

    elif performance_rating < 3 :
        bonus_amount = 0

        return bonus_amount

# The Second Function : Calculating Tax

def calculate_tax(gross_salary) :

    if gross_salary < 3000 : 
        tax_amount = 0

        return tax_amount

    elif  gross_salary >= 3000 and gross_salary <= 7000 : 
        tax_amount = 0.1 * gross_salary

        return tax_amount
    
    elif gross_salary > 7000 : 
        tax_amount = 0.15 * gross_salary

        return tax_amount
    
# The Third Function : The Control Function

def main_hr_app() : 
    name = input("Please Enter Employee's Name: ")
    department = input("Please Enter The Employee's Work Department: ")
    base_salary =float (input("Please Enter Employee's Base Salary ( Salary Can't Be Negative ): "))

    # Data Validation For Salary:
    while(base_salary < 0):
        print("\nInvalid Salary\n")
        base_salary = float (input("Please Enter A Valid Salary ( Salary Can't Be Negative ):"))
    
        
    performance_rating = int (input("Please Enter Employee's Performance Rating ( Integer From 1 to 5 ): "))

    # Data Validation For Performance Rating:
    while(not (performance_rating >= 1 and performance_rating <= 5)):
        print("\nInvalid Performance Rating\n")
        performance_rating = int (input("Please Enter A Valid Performance Rating ( Integer From 1 to 5 ):"))


    # Calling Functions To Calculate Bonus & Tax:

    bonus_amount = calculate_bonus(base_salary , performance_rating)
    gross_salary = base_salary + bonus_amount
    tax_amount = calculate_tax(gross_salary)

    net_salary = gross_salary - tax_amount

    # Printing The Output To The User
    print(f"\n\nEmployee Name: {name.capitalize()} in {department.capitalize()} Department\n")
    print(f"Employee's Base Salary = {base_salary:.2f}$\n")
    print(f"Bonus = {bonus_amount:.2f}$\n")
    print(f"Tax = {tax_amount:.2f}$\n")
    print("*" * 40)
    print(f"Employee's Net Salary ==> {net_salary:.2f}\n")
    print("\n\n *** Thank You For Using Our Program (: ***")
    

# Run The Program 

main_hr_app()


