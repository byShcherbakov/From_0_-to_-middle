# импорт с другого ФАЙЛА
from idlelib.macosx import readSystemPreferences

# import MYtest

print('1 Этап')
# print(MYtest.mentor)
# print(MYtest.print_info())
# MYtest.print_info()# вызов функции

print('2 Этап')
# второй вр чтобы не прописывать название Ф.
# from MYtest import print_info,mentor
# вместо print_info  мож указывать все что есть в MYtest
# print_info()
# print(mentor)

print('3 Этап')

# третий вр чтобы не прописывать название Ф. испортирвоать все с помощью *

from MYtest import *
print(mentor)
print_info()

# работа с папками чтобы мож было фун брать с друго файла в другом каталоге
from info_for.Creat_Fun import print_ticket

print_ticket('BossA','BOSSS')

# импортировать библ
import  math
import datetime # работа с датами
import  random


print(math.sqrt(25))
print(datetime.datetime.now())
print(random.randint(1,10))

# импортировать внешние библ
# .vevn виртуальное окружение
# pip install colorama
# python3 -m venv venv - скачать вирут и назвал ее ласт слово -> venv
# активировать venv/bin/activate  для li osMac
# активировать venv\Scripts\activate для Win
# дальше скач что хоч pip install _название__lib__

from colorama import init,Fore,Style

print(Fore.GREEN + "Good")
print(Fore.RESET + "okey")
print(Fore.YELLOW + "50/50")
print(Fore.RED+ "Bad")




