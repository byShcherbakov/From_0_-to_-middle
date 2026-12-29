# Создание ООП


# Абстракция
# self - всегда первой будет - это ссылка от куда она создается
class User:
    # инциализация полей
    def __init__(self,name,age):
        self.name = 'Boss'
        self.name = name
        self.age = age
        self.isPeople = True

    def say_hello(self,to_name):
        self.age +=1
        print(f"Hi - {to_name} and Age: {self.age}")



# экзмепляр класаа
#User1 = User()
User2 = User('boss',21)


print(User2.name)
print(User2.say_hello(to_name = "Ilya"))
