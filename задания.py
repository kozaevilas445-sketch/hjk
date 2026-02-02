for i in range(1, 11):
    print(2 * i, end=" ")

price = float(input("Введите сумму покупки: "))

if price > 1000:
    price *= 0.9
    
print(price)