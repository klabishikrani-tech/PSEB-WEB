class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def average(self):
     return sum(self.marks) /len(self.marks)

    def grade(self):
       avg = self.average()
       if avg >=80:
        return"A"
       elif avg >=70:
        return"B"
       elif avg >=60:
         return"C"
       else:
         return"F"

    def report(self):
        print(f"{self.name}: average {self.average():.1f}, grade {self.grade()}")

Student("Ali", [85, 90, 78]).report()
Student("Sara", [65, 70, 72]).report()
Student("Hamza", [40, 55, 50]).report()

                                                                                                   