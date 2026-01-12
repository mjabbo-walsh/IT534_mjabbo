class Validator():

    def __init__(self):
        # not allowed chars
        self.name_bad_chars = ['!','"','@','#','$','%','^','&','*','(',')','_','=','+',',','<','>','/','?',';',':','[',']','{','}','\\']
        self.email_bad_chars = ['!','"','\'','#','$','%','^','&','*','(',')','=','+',',','<','>','/','?',';',':','[',']','{','}','\\']

    def validate_name(self, passed_name):
        # validate no empty andreject not allowed chars and require letters/spaces 
        if not passed_name or not passed_name.strip():
            print("Your name cannot be blank")
            return False

        for character in passed_name:
            if character in self.name_bad_chars:  # use self.name_bad_chars 
                print("Your name contains invalid characters")
                return False

        # ensure name is  letters/spaces
        cleaned = passed_name.replace(" ", "")
        if not cleaned.isalpha():
            print("Your name must be primarily letters (A-Z/a-z) and spaces")
            return False

        return True

    def validate_email(self, passed_email):
        # validate no empty and reject not allowed chars and require alphanumeric and allowed symbols
        if not passed_email or not passed_email.strip():
            print("Your email cannot be blank")
            return False

        for character in passed_email:
            if character in self.email_bad_chars:
                print("Your email has bad characters in it")
                return False

        allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@._")
        for character in passed_email:
            if character not in allowed:
                print("Your email must be primarily alphanumeric and may include @ . _ only")
                return False

        #email validation looking for @ not in input
        if "@" not in passed_email:
            print("Your email must contain '@'")
            return False

        return True

    def validate_user_type(self, passed_type):
        # call lower() not lower
        if passed_type.lower() == "s" or passed_type.lower() == "i":
            return True
        else:
            print("The provided user type is invalid")
            return False

    def validate_student_id(self, passed_id):
        
        if passed_id.isdigit() and len(passed_id) <= 7:
            return True
        else:
            print("The provided student ID is invalid")
            return False

    #   this function was outside the class indent. 
    def validate_instructor_id(self, passed_id):
        if passed_id.isdigit() and len(passed_id) <= 5:
            return True
        else:
            print("The provided instructor ID is invalid")
            return False

    #   this function was outside the class indent. 
    def validate_value(self, passed_value):
        if passed_value and str(passed_value).strip():
            return True
        else:
            print("You must provide a value")
            return False

