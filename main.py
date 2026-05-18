import json
from Person import Person
from Employee import Employee
from Car import Car
from Office import Office

def main():
    iti_office = Office("ITI")
    
    car1 = Car("Fiat", 100, 80)
    emp1 = Employee("Ahmed", 1000, "Happy", 100, 1, car1, "ahmed@example.com", 2000, 20)
    
    car2 = Car("Kia", 100, 100)
    emp2 = Employee("Sara", 500, "Tired", 80, 2, car2, "sara@example.com", 1500, 50)
    
    iti_office.hire(emp1)
    iti_office.hire(emp2)

    print("--- Testing Person Methods ---")
    emp1.sleep(6)
    print(f"{emp1.name} mood after sleeping 6 hours: {emp1.mood}")
    emp1.eat(3)
    print(f"{emp1.name} health rate after eating 3 meals: {emp1.healthRate}")
    emp1.buy(1)
    print(f"{emp1.name} money after buying 1 item: {emp1.money}")

    print("\n--- Testing Employee & Car Methods ---")
    emp1.work(8)
    print(f"{emp1.name} mood after working exactly 8 hours: {emp1.mood}")
    
    print(f"\n{emp1.name} is driving to work:")
    emp1.drive(emp1.distanceToWork)
    print(f"{emp1.name}'s car fuel after driving: {emp1.car.fuelRate}")
    
    print("\nSending email:")
    emp1.send_mail("manager@iti.com", "Task Finished", "I have completed the Python lab.", "Manager")

    print("\n--- Testing Office Methods ---")
    iti_office.check_lateness(1, 8.5)
    print(f"{emp1.name} salary after lateness check (moved at 8.5): {emp1.salary}")

    # save data of the ITI office in a json file
    office_data = {
        "office_name": iti_office.name,
        "employees_num": Office.employeesNum,
        "employees": []
    }
    
    for emp in iti_office.get_all_employees():
        emp_dict = {
            "id": emp.id,
            "name": emp.name,
            "email": emp.email,
            "salary": emp.salary,
            "distanceToWork": emp.distanceToWork,
            "money": emp.money,
            "mood": emp.mood,
            "healthRate": emp.healthRate,
            "car": {
                "name": emp.car.name,
                "fuelRate": emp.car.fuelRate,
                "velocity": emp.car.velocity
            } if emp.car else None
        }
        office_data["employees"].append(emp_dict)

    with open("iti_office.json", "w") as f:
        json.dump(office_data, f, indent=4)
    
    print("\nData saved to iti_office.json")

if __name__ == "__main__":
    main()