day = input("Введи день недели: ").lower()

if day == "суббота" or day == "воскресенье":
    print("Выходной")
else:
    print("Работа")