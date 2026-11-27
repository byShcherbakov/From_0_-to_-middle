name = 'Ilya Shcher'
print('ya' in name) #вывод даст True так как содержит в перменной два символа  ya

print('_________STR_________')
name_str = 'ggKFLD'
print(name_str)
print(name_str.capitalize())#первую букву сделает в заглавную
print('________LIST_______')
l =[ 12,'sdasds','asdasdsadasdasdsadfv21rfwef',12.45]
print(l)
print(l[2])
print(len(l[1]))
print(type(l))
print(12 in l)

my_list = [1,4,3244,324,-23]
print(sum(my_list))
print(max(my_list))
print(min(my_list))

#my_list.append('asddfasd')
print(my_list)
#my_list.insert(0,'1st')#указать куда добавить
print(my_list)

#удаление значению по инексу
my_list.pop(0)
print(my_list)

#удаление по значению
my_list.remove(4)
print(my_list)

#Сортировка
my_list.sort()
print(my_list)

#Сортировка в обратном порядке
my_list.sort(reverse=True)
print(my_list)


print('______________')
#получение знач из списка
for i in my_list:
    print(i)

print('______________')
#вывод с индексом + знач
words = [ 'st','sec','thx']
for index,el in enumerate(words):
    print(index,el)

print('______________')
#преобразования текста в список

string = 'Я будущий разаб на пайтоне AI'
print(string.split()) # создание списка
