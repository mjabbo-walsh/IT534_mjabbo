class Person():

    # allow program/degree/institution to be optional so Student/Instructor can pass what they have
    def __init__(self, name, email, id, program=None, degree=None, institution=None):
        self.name = name
        self.email = email
        self.id = str(id)  # store as string for concatenation
        self.program = program
        self.degree = degree
        self.institution = institution

    def displayInformation(self):
        print("Name: " + self.name)
        print("Email: " + self.email)  # was printing self.name. fixed
        print("ID: " + self.id)