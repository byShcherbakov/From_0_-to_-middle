from Dict import user

try:
    number = int(input("Введите число: "))
    print(10 / number)
except Exception as error:
    print(error)
    print("Перехват всех ошибок")
else:# если не произойдет ошибка то выведится результат
    print("не произошла ошибка")
finally:#  выведет всегда
    print('okey - finally ')

# ВЫБРАСЫВАТЬ Ошибку рандомно
age = int(input())
if age < 0:
    raise ZeroDivisionError("Введите корректный возраст")
else:
    print(f'goog age: {age}')


'''
except ZeroDivisionError:
    print("Ошибка ZeroDivisionError")
    print("ошибка из за ввода 0")
except ValueError:
    print("Ошибка ValueError")
    print("ошибка из за текста")
'''

# Перехват всех ошибок
# Exception

# Обрабатывать эти ошибки:
# 1) ZeroDivisionError - ввод нуля если
# 2)ValueError - ввод текста когда требуется число

print("_____HomeWork______")

try:
    user = {
    'name':'Boss',
    'age':21,
        }
    print(user.email)
except Exception:
    print("Ошибка => нету email в словаре")
finally:
    print("TheEnd")
