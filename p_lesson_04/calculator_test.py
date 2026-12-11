# from calculator import Calculator


# calculator = Calculator()

# # + + (проверка сложения положительных чисел)
# # - - (проверка сложения отрицательных чисел)
# # - + (проверка сложения отрицательного и положительного чисел)
# # . . (проверка сложения чисел с запятой)
# # n 0 (проверка сложения числа с 0)

# print("start")
# res = calculator.sum(4, 5)
# assert res == 9

# res = calculator.sum(-6, -10)
# assert res == -16

# res = calculator.sum(-6, 6)
# assert res == 0

# # round result (подуммать над функцией округления) ?
# res = calculator.sum(5.6, 4.3)
# res = round(res, 1)
# assert res == 9.9

# res = calculator.sum(10, 0)
# assert res == 10

# # проверка деления
# res = calculator.div(10, 2)
# assert res == 5

# numbers = []
# res = calculator.avg(numbers)
# assert res == 0

# numbers = [1,2,3,4,5,6,7,8,9,5]
# res = calculator.avg(numbers)
# assert res == 5

# res = calculator.div(10, 0)
# assert res == None

# print("finish")
