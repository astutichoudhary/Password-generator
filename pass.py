import random 


def generate():
    num = ("1234567890")
    alpha = ("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    spl = ('!"#\$%&'"()*+,-./:;<=>?@[\]^_{|}~`'")

    print("----Welcome to Python Random password generator----")

    pass_type = input("Enter the type of password you want to generate.\nalpha/numeric/special/alphanumeric/mixed.\n")
    type = pass_type.lower()

    len_pass = random.randint(10,16)
    password = ""
    
    if(type=="alpha"):
        for i in range(1,len_pass+1):
            character = random.choice(alpha)
            password += character
    elif(type=="numeric"):
        for i in range(1,len_pass+1):
            character = random.choice(num)
            password += character
    elif(type=="special"):
        for i in range(1,len_pass+1):
            character = random.choice(spl)
            password += character
    elif(type=="alphanumeric"):
        for i in range(1,len_pass+1):
            character = random.choice(alpha+num)
            password += character
    elif(type=="mixed"):
        for i in range(1,len_pass+1):
            character = random.choice(alpha + num + spl)
            password += character
    else:
        print("Invalid input.")

    print(f"Your password is {password}")


generate()