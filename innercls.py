class Company:
    def __init__(selfC,Company_name,Company_worth):
        selfC.Company_name=Company_name
        selfC.Company_worth=Company_worth
        selfC.EmployeesList=[]
    
    class Employee:
        def __init__(selfE,name,age,position):
            selfE.name=name
            selfE.age=age
            selfE.position=position

        def EmployeeDetails(selfE):
            return f"{selfE.name} | {selfE.age} | {selfE.position}"
    
    def addEmployee(selfC,name,age,position):
        new_Employee=selfC.Employee(name,age,position)
        selfC.EmployeesList.append(new_Employee)

    def listEmployees(selfC):
        return [employee.EmployeeDetails() for employee in selfC.EmployeesList]
    
company1=Company("Khuba Industries","1.2b$")
company1.addEmployee("Tejas","18","owner")
company1.addEmployee("Shrujan","13","CEO")
company1.addEmployee("Rahul","19","Manager")
print(company1.listEmployees())


