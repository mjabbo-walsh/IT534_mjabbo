from classes.student import Student
from classes.instructor import Instructor
from classes.validator import Validator
 
college_records = []
my_validator = Validator()

while True:

    ind_type_valid = False
    while ind_type_valid == False:
        ind_type = input("Are you a Student or Instructor? Type: 'S' or 'I' ")
        ind_type_valid = my_validator.validate_user_type(ind_type)
        

    ind_name_valid = False
    while ind_name_valid == False:
        your_name = input("Enter your name: ")
        ind_name_valid = my_validator.validate_name(your_name)  #set the correct flag

    ind_email_valid = False
    while ind_email_valid == False:
        your_email = input("Enter your email: ")
        ind_email_valid = my_validator.validate_email(your_email)

    if ind_type.lower() == "s":  # fixed call lower()
        ind_id_valid = False
        while ind_id_valid == False:
            your_id = input("Enter your Student ID: ")
            ind_id_valid = my_validator.validate_student_id(your_id)  #corrected method name

        ind_program_valid = False
        while ind_program_valid == False:
            your_program = input("Enter your Program of Study: ")
            ind_program_valid = my_validator.validate_value(your_program)

        
        tmp_student = Student(your_name, your_email, your_id, your_program)
        college_records.append(tmp_student)

    else:
        ind_id_valid = False
        while ind_id_valid == False:
            your_id = input("Enter your Instructor ID: ")
            ind_id_valid = my_validator.validate_instructor_id(your_id)

        ind_degree_valid = False
        while ind_degree_valid == False:
            your_degree = input("Enter your Highest Degree: ")
            ind_degree_valid = my_validator.validate_value(your_degree)

        ind_institution_valid = False
        while ind_institution_valid == False:
            your_institution = input("Enter the Last Institution you Graduated from: ")
            ind_institution_valid = my_validator.validate_value(your_institution)

        # created Instructor removed {}
        tmp_instructor = Instructor(your_name, your_email, your_id, your_degree, your_institution)
        college_records.append(tmp_instructor)

    # assignment operator = not comparison == and removed 'continue'
    cont = input("Would you like to add another record (Y/N)? ")
    if cont.lower() == "n":
        break

# print each record properly. previous code printed the list in loop
print("\n--- All College Records ---")
for record in college_records:
    record.displayInformation()
    print("-" * 30)