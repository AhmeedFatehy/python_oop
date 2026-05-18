from Employee import Employee

class Office:
    employeesNum = 0

    def __init__(self, name, employees=None):
        self.name = name
        self.employees = employees if employees is not None else []
        Office.change_emps_num(len(self.employees))

    def get_all_employees(self):
        return self.employees

    def get_employee(self, empId):
        for emp in self.employees:
            if emp.id == empId:
                return emp
        return None

    def hire(self, employee):
        self.employees.append(employee)
        Office.change_emps_num(1)

    def fire(self, empId):
        emp = self.get_employee(empId)
        if emp:
            self.employees.remove(emp)
            Office.change_emps_num(-1)

    def deduct(self, empId, deduction):
        emp = self.get_employee(empId)
        if emp:
            emp.salary -= deduction

    def reward(self, empId, reward_amount):
        emp = self.get_employee(empId)
        if emp:
            emp.salary += reward_amount

    def check_lateness(self, empId, moveHour):
        emp = self.get_employee(empId)
        if emp:
            targetHour = 9
            is_late = Office.calculate_lateness(targetHour, moveHour, emp.distanceToWork, emp.car.velocity)
            if is_late:
                self.deduct(empId, 10)
            else:
                self.reward(empId, 10)

    @staticmethod
    def calculate_lateness(targetHour, moveHour, distance, velocity):
        time_needed = distance / velocity if velocity > 0 else 0
        arrival_time = moveHour + time_needed
        if arrival_time > targetHour:
            return True
        else:
            return False

    @classmethod
    def change_emps_num(cls, num):
        cls.employeesNum += num