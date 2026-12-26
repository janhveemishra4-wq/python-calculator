while True:
    op = input("Operator (+ - / *) ya q: ")
    if op == "q":
        break
    if op not in ["+", "-", "/", "*"]:
        print("wrong operator")
        continue
    a= float(input("first number: "))
    b= float(input("second number: "))
    if op== "+":
        print(a + b)
    elif op== "-":
          print(a - b)
    elif op== "*":
         print(a * b)
    elif b== 0:
        print("cannot divide 0")
    else:
        print(a / b)
        
