print("Calculator\nChoose the first number:")
a = float(input())
print("Choose the second number:")
b = float(input())
print("Choose what to do\n1)+ 2)- 3)/ 4)*")
Answ = int(input())
if Answ == 1:
    print("Answer:", a + b)
elif Answ == 2:
    print("Answer:", a - b)
elif Answ == 3:
    print("Answer:", a / b)
elif Answ == 4:
    print("Answer:", a * b)
else:
    print("Incorrect choose")
