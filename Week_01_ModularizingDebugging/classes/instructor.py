from classes.person import Person 
class Instructor(Person):

    # add self and correct parameters 
    def __init__(self, name, email, id, degree, institution):
        super().__init__(name, email, id, degree=degree, institution=institution)  
        self.degree = degree
        self.institution = institution

    # add self and display
    def displayInformation(self):
        super().displayInformation()  # FIX: augmentation
        print("Degree: " + self.degree)
        print("Institution: " + self.institution)