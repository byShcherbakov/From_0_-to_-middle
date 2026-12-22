# Создание функций

def draw_symbol(text,count):
    print(text*count)

draw_symbol("124",2)

print("____HomeWORK___")

def print_ticket(name,film):
    print(f"Биллет для {name} на фильм {film}")

print_ticket('BossA','BOSSS')
print("____HomeWORK___END")

# Возвращение значений

def double(number):
    res = number * 2
    return res

num = 5
print(double(num))

# может быть несклько варинтов
def check_number(number):
    if number > 0:
        return "+"
    else:
        return " -"
    return "0"

nu = 4
print(check_number(nu))

print("____HomeWORK___")
def get_square(x):
    return x*x;

res = get_square(4)
print(res+10)

def check_age(age):
    if(age < 12):
        return 'Ребенок'
    elif(age >= 12 and age <= 17):
        return 'Подросток'
    elif(age >= 18 ):
        return 'Взрослый'

N = check_age(243)
print(N)

print("____HomeWORK___END")

def print_alex():
    birth_year = 356
    gg = "Жж"
    print('fgdsdfdsfdsfdsgdsgdsg',birth_year,"dasdddfa")
    print(f"fdsfdsfsdfsdfdsf локалка: {locals()}") # locals - позволяет выводит значения с функции область видимости


print_alex()

#print(birth_year)


# Как можно еще предавать аргументы

# 1 вр передачи параметров когда мало аргументов
def draw_line(symbol,count):
    print(symbol*count)

draw_line('1',6)


# 2 вр передачи параметров когда много аргументов
def make_circle(x,y,radius,line_wight,fill):
    pass

make_circle(x=200,y=100,radius =12 ,line_wight = 2.5,fill = True)

# указать любое кол- во параметров
def sum_arg(*args):
    print(sum(args))
    print(type(args))

    '''
    sumTotal = 0
    for num in args:
        sumTotal +=num
            
    returns umTotal;
    '''
sum_arg(1,2)

# передавать именованные переменные

def print_info(*args,**kwargs):
    for dd,inFo in kwargs.items():
        print(dd,inFo)
    print(args)

print_info(123424.21312,12312 ,city ="Spb",age = "21",info = True )

print("____HomeWORK___")

def get_average(*args):
    conut = 0
    sum = 0
    for i in args:
        conut +=1
        sum += i
    return sum/conut

print(get_average(1,2,3,4))