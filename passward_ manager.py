passward = input("enter the passward :")
has_upper = False
has_lower = False
has_digit = False
has_symbol = False

symbols = "!@#$%^&*(){}[]<>,.?/"
for i in passward:
    if i.isupper():
        has_upper = True
    elif i.islower():
        has_lower = True
    elif i.isdigit():
        has_digit = True
    elif i in symbols:
        has_symbol = True

if len(passward)>=8 and has_upper and has_lower and has_digit and has_symbol:
    print("..Strong Password..")

elif len(passward)>6 and (has_upper or has_lower) and has_digit:
    print("..Medium password..")

else:
    print("..Weak Password..")