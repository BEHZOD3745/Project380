n = int(input("Введиет число"))

if n == 0 :
    print("Нулевое число")

else : 
    if n > 0 :
        sign = "Положительное"

    else:
        sign = "Отрицательное"

    if n % 2 == 0:
        parity = "Четное"
    
    else:
        parity = "Нечетное"

print(f"{sign} {parity} число")