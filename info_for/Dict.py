#Создание словарей


# нужен для описания параметров объекта
# хранить ключ - значение
# удобно объявлять сущность какого-нибудь объекта
# Ключи всегда уникальные!!!!!!!!!!
autor = {
    "name":"Boss",
    "age": 21,
    "Boss?":True
}

# Обращение к полям
print(autor["age"])
# добавление в список если нет значения то выведет None если напистаь ключ в словарь то не будет применяться и выводится старт
print(autor.get("NewInfo","Start!!!!"))

#autor["age"] = 22
#autor["Boss?"] = False

print(autor)

#  Удаление по ключу
#delg = autor.pop("Boss?")
#print(autor,delg)

# Перебирать словарь через For

print("_________________________")
# выводит ключи
for pair in autor.keys():
    print(pair)
#вывод списка
print(list(autor.keys()))

print("_________________________")
# выводит значения
for pair1 in autor.values():
    print(pair1)

print("_________________________")
# И ключ и значения сразу ВЫВОДЯТСЯ
for pair2 in autor.items():
    print(pair2)

print("__________HomeWork_____")

user = {
    "Fsname":"Boss",

    "age": 21,
    "Town":"Spb",
    "Boss?":True
}
print(user["Fsname"])
print(user.get("Secname","Sh"))
user["Town"] = "MsK"
user["Learn_Phyton"] = True
user.pop("Town")
for index,val in user.items():
    print(f"{index} - {val}")
