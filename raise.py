try:
    age=int(input("Enter your age: "))
    if age<18:
        raise ValueError("age must be greater than 18")
    else:
        print("the age is valid")
except ValueError as e:
    print("age is not valid",e)