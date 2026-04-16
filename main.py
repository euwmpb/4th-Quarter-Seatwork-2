
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        print("Hi! My name is " + self.name +
              ". I am from section " + self.section +
              ", and my favorite subject is " + self.favorite_subject + ".")

c1 = Classmate("Euwen", "10-Emerald", "Science")
c2 = Classmate("Nithan", "10-Emerald", "English")
c3 = Classmate("Paul", "10-Ruby", "Math")
c4 = Classmate("Mason", "10-Sapphire", "SS")
c5 = Classmate("Arryn", "10-Diamond", "PE")

classmates = [c1, c2, c3, c4, c5]

for student in classmates:
    student.introduce()