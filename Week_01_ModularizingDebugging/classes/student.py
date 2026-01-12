from classes.person import Person 

# Student  inherit from Person 
class Student(Person):

    #collect required fields (name, email, id, program)
    def __init__(self, name, email, id, program):
        super().__init__(name, email, id, program=program)  # fix super() 
        self.program = program

    # display
    def displayInformation(self):
        super().displayInformation()  
        print("Program: " + self.program)