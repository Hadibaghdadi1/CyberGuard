def privateemployee(name, salary, designation):
    print(f"Employee Name {name}, Salary {salary}, Designation {designation}")


def publicemployee(name, salary, designation):
    name = input("Enter employee name ")
    salary = float(input("Enter employee salary "))
    designation = input("Enter employee designation ")
    if name == "Mark":
        print("Hi Mark")
    elif salary >= 90000:
        print("Hi your salary is high")
    elif designation == "Manager":
        print("Hi you are manager in a public company:")
    else:
        privateemployee(name, salary, designation)

publicemployee("", 0, "")