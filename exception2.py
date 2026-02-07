try:
    num1,num2 = eval(input("enter two numbers sepreated by comma :"))
    result = num1/num2
    print("the result of divison is",result)
except ZeroDivisionError:
    print("divison by zero is not possible")

except SyntaxError:
    print("comma is missing. please enter two numbers sepreated by comma")

except:
    print("wroung input")

else:
    print("no exception occured")

finally:
    print("execution completed")