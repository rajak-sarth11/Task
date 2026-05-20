from abc import ABC, abstractmethod

# =====================
# Abstract Base Class
# =====================
class Person(ABC):
    def __init__(self, name):
        self._name = name  # encapsulation (protected)

    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def get_details(self):
        pass


# =====================
# Student Class
# =====================
class Student(Person):
    total_students = 0
    school_name = "DPS"

    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll
        self.increment()

    def get_role(self):
        return "Student"

    def get_details(self):
        return f"Name: {self._name}, Roll: {self.roll}, School: {self.school_name}"

    @classmethod
    def increment(cls):
        cls.total_students += 1

    @classmethod
    def create(cls, data):
        # Factory / alternative constructor
        name, roll = data.split(',')
        return cls(name.strip(), int(roll.strip()))

    @staticmethod
    def school_rules():
        return "School timing is 8 AM to 2 PM"


# =====================
# Teacher Class
# =====================
class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def get_role(self):
        return "Teacher"

    def get_details(self):
        return f"Name: {self._name}, Subject: {self.subject}"


# =====================
# School (Composition)
# =====================
class School:
    def __init__(self):
        self.people = []

    def add_person(self, person):
        self.people.append(person)

    def show_all(self):
        print("\n--- School Members ---")
        for p in self.people:
            print(f"{p.get_role()} -> {p.get_details()}")


# =====================
# Main Execution
# =====================
if __name__ == "__main__":
    # Create students
    s1 = Student("Aman", 101)
    s2 = Student.create("Rahul, 102")

    # Create teacher
    t1 = Teacher("Sharma Sir", "Math")

    # School management
    school = School()
    school.add_person(s1)
    school.add_person(s2)
    school.add_person(t1)

    school.show_all()

    print("\nTotal Students:", Student.total_students)
    print("Rules:", Student.school_rules())
