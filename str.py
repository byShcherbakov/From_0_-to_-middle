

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
createList = string.split() # создание списка
print(type(createList))
print(createList)

ip  = '127.422.423.13'
info = ip.split('.')# аргумент,который разъединяет символы
print(info[0])
print('____обратная конвертация из списк в строку__')
SF = ' '.join(createList)
print(SF)

#списочное выражение
numbers = []
for i in range(6):
    numbers.append(i)
print(numbers)
# or
numbers = [i for i in range(6)]


print('_______1_______')


Numbers = [12,5,8,99,3,8]
print(Numbers[0])
print(Numbers[-1])

print( 8 in Numbers )
print(sum(Numbers))
print(max(Numbers))
print(min(Numbers))

print('_______2_______')

gods = ['Zeus','Apollo','Ares']
print(gods)
gods.append('Hermes')
gods.insert(1,'Hades')
print(gods)
gods.remove('Apollo')
print(gods)
deld = gods.pop(-1)
print(gods,deld)