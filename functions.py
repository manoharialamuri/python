# def func_name():
#     print("Hello")

# func_name()

def cal(num1, num2, operators):
    #return will gives None as output
    if operators == "add":
        res = num1 + num2
    elif operators == "sub":
        res = num1 - num2
    elif operators == "mul":
        res = num1 * num2
    else:
        if num2 > num1:
            res = num1 / num2
        else:
            res = num2 / num1
    return res

# num1 = int(input("Enter First Number: "))
# num2 = int(input("Enter Second Number: "))
# operators = input("Enter Operatore(add, sub, mul, div): ")
# operators_list = "add sub mul divi".split()
# print(operators_list)

# operators = operators.lower()
# if operators in operators_list:
#     res = cal(num1, num2, operators)
#     print(res)
# else:
#     print("check your inputs")

# Map
num1, num2 = map(int, input("Enter two numbers: ").split())
#num1, num2 = int(num1), int(num2)
#print(num1, num2, type(num1), type(num2))
operators = input("Enter Operatore(add, sub, mul, div): ")
operators_list = "add sub mul div".split()
operators = operators.lower()
if operators in operators_list:
    res = cal(num1, num2, operators)
    print(res)
else:
    print("check your inputs")