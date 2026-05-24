# Conditions in python
# if, else, else if or elif

# How to accept input from user
# The return datatype of input function is string
#environment = input("Enter your environment: ")
#print(environment, type(environment))
#print(environment+123) #can only concatenate str (not "int") to str

#num = int(input("enter a number: "))
#print(num+123)

# If the provided environment PROD, a change ticket is necessary
# For all other non-prod environments, it is not necessary to provide a change ticket
# For staging environment, user need to login with his credentials
# To debug issues on the PROD environment that are reported by the users, an incident ticket is necessary


chn_ticket = False
inc_ticket = False
is_issue = "No"

env = input("Enter Environment Name: ")
env = env.upper()

if env == "PROD":
    is_issue = input("Is issue reported by users(Yes/No): ")
    if is_issue == "Yes":
        inc_ticket = input("Enter Incident Ticket Number: ")
        if len(inc_ticket) > 0:
            print("Resolve Issue ASAP")
        else:
            print("Enter a valid Ticket Number")
    else:
        chn_ticket = input("Enter Change Ticket Number: ")
        if len(chn_ticket) > 0:
            chn_ticket = True
            print("Please proceed with change activity")
        else:
            print("Change ticket is necessary")
elif env == "STAGING":
    print("login with user credentials")
else:
    print("you are in non-prod environment")