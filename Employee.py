import re
from Person import Person
from Mail import EmailComposer

class Employee(Person):
    def __init__(self, name, money, mood, healthRate, id, car, email, salary, distanceToWork):
        super().__init__(name, money, mood, healthRate)
        self.id = id
        self.car = car
        self.email = email
        self.salary = salary
        self.distanceToWork = distanceToWork

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 1000:
            self._salary = 1000
        else:
            self._salary = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        regex = r'^\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        if re.match(regex, value):
            self._email = value
        else:
            print(f"Invalid email format: {value}")
            self._email = None

    def work(self, hours):
        if hours == 8:
            self.mood = Person.moods[0]
        elif hours > 8:
            self.mood = Person.moods[1]
        elif hours < 8:
            self.mood = Person.moods[2]

    def drive(self, distance):
        self.car.run(self.car.velocity, distance)

    def refuel(self, gasAmount=100):
        self.car.fuelRate += gasAmount

    def send_mail(self, to, subject, msg, receiver_name):
        email_composer = EmailComposer()
        email_composer.send_mail(self.email, to, subject, msg, receiver_name)