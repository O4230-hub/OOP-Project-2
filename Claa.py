STUDENT_FILE ="students.txt"

class Student:
    def _init_(self, name, student_id,grade):
        self.name = name
        self.student_id = student_id
        self.grade = grade

    def add_grade(self,grade):
        self.grade.append(grade)
    def average_grade(self):
        return sum(self.grade) / len(self.grade) if self.grade else 0
    def category(self):
        avg = self.average_grade()
        
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"  
    
    def get_details(self):
        return f"Name: {self.name},Student ID: {self.student_id},Grades: {self.grade},Average: {self.average_grade():.2f},Category: {self.category()}"

class GradeBook:
    def _init_(self):
        self. students =  []

    def  add_student(self, student: Student):
        self.students.append(student)
        
    def get_student(self, student_id: str):
        for student in self.students:
            if student.student_id == student_id:
                return student.get_details()
        return "Student not found."
         
    def save_to_file(self, filename="students.txt"):
        with open(filename, "w") as f:
           for student in self.students:
              grade= ",".join(map(str, student.grade))
              f.write(f"{student.student_id}|{student.name}|{grade}\n")
    
    def load_from_file(self, filename="students.txt"):
        try:
            with open(filename, "r") as f:
               for line in f:
                   student_id, name, grades_str = line.strip().split("|")
                   grades = [int(g) for g in grades_str.split(",")] if grades_str else []
                   self.students.append(Student(student_id, name, grades))
        except FileNotFoundError:
         pass
 
def main():
    gradebook = GradeBook()
    gradebook.load_from_file(STUDENT_FILE)

    while True:
        print("\n1. Add Student\n2. View Student\n3. Save & Exit")
        decision = input("Choose an option: ")

        if  decision == "1":
            name = input("Enter student name: ")
            student_id = input("Enter student ID: ")
            grades = list(map(int, input("Enter grades separated by commas: ").split(",")))
            student = Student(name, student_id, grades)
            gradebook.add_student(student)
            print("Student added successfully.")

        elif  decision == "2":
            student_id = input("Enter student ID to view: ")
            result = gradebook.get_student(student_id)
            print(result)

        elif decision == "3":
            gradebook.save_to_file(STUDENT_FILE)
            print("Data saved. Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")
            

if __name__== "_main_":
    main()