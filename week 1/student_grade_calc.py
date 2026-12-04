#Student Grade Calculator:
#Take marks as input, calculate average & assign grades

class students:
    def __init__(self,name,sub_marks1,sub_marks2,sub_marks3):
        self.name = name
        self.sub_marks1 = sub_marks1
        self.sub_marks2 = sub_marks2
        self.sub_marks3 = sub_marks3

    def calc_avg(self):
        avg = round ((self.sub_marks1 + self.sub_marks2 + self.sub_marks3)/3)
        return avg

    def grades(self):
        avg = self.calc_avg()
        if avg >=90:
            return("A") 
        elif avg >=80:
            return("B") 
        elif avg >=70:
            return("C") 
        elif avg >=60:
            return("D") 
        else:
            return("E")

student1 = students("balaji    ",75,88,96)
student2 = students("sweatha   ",73,85,45)
student3 = students("ram kumar ",43,47,67)
student4 = students("balaji    ",78,75,35)

print(student1.name + " Average : " + str(student1.calc_avg()) + "/100" + " Grade : " + student1.grades())
print(student2.name + " Average : " + str(student2.calc_avg()) + "/100" + " Grade : " + student2.grades())
print(student3.name + " Average : " + str(student3.calc_avg()) + "/100" + " Grade : " + student3.grades())
print(student4.name + " Average : " + str(student4.calc_avg()) + "/100" + " Grade : " + student4.grades())