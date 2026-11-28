# создание кортеджа и структуры
#  аналог списков,но не изменяемый
# нужно чтобы данные не изменялись особо

my_list  = ["Jun","Mid","Sen"]

my_tuple  = ("Jun","Mid","Sen",[1,2,3]) # создание кортеджа и есть изменяемый,но это внути кв кавычек

my_tuple[-1].append(4)
print(my_tuple)

print('______________')
# Распаковка
my_tuple1  = ("Jun","Mid","Sen")  #1 эл к первой 2 ко второму эл 3 к третьему эл
Jun,Mid,Sen = my_tuple1
print(Jun)
print(Mid)
print(Sen)



#  МНОЖЕСТВЕННОСТЬ - УНИКАЛЬНОСТЬ ОБЪЕКТОВ
print('______________')
numbers = { "Py","Js","C#"}
print(numbers)
numbers.remove("C#")
numbers.add("C++")
print(numbers) # Вывод рандомный из
print('______________')
#  можно так убрать дубликаты
numbers = ["Py","Js","C#","C#"]
end = set(numbers) # преобразования во множества
print(end)

my_set1 = {1,2,3,4,5}
my_set2 = {3,4,6,7,8}

# объединение
print(my_set1 | my_set2)

# Пересечение
print(my_set1 & my_set2)

# Разность
print(my_set1 - my_set2)
print(my_set1 - my_set2)

# Симметрическая разность
print(my_set1 ^ my_set2)

print("_____HomeWork______")

student = ("Boss",22,"Phyton")
name,age,language = student
print(name)
print(age)
print(language)

words = ["Phyton","code","list","Phyton","set","code","tuple"]

print(words)
# set - хранит ток уникальные элементы
print(len(set(words)))
print("tuple" in words)
words.append("loop")
words.remove("list")
print(words)
