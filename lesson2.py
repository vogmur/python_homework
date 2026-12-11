
globalVar = 1

def printGlobal():
    print("Из функции printGlobal (глобальная):", globalVar)

def printLocal():
    localVar = 2
    print("Из функции printLocal (локальная):", localVar)
    print("Из функции printLocal (глобальная):", globalVar)

printGlobal()
printLocal()

print("---Проверка на ошибку---")
# 3. Попытка вывести локальную переменную из глобальной области видимости
# Раскоментируй строку ниже, чтобы увидеть ошибку
print("Попытка вывести localVar снаружи:", localVar)