#my_list = ['goodbye', 'hello', 'thanks', 'please']
#1. проверить, есть ли в этом списке строка hello, если да - вывести True, если нет - False
#2. вывести индекс этого элемента - здесь пункт 2

my_list = ['goodbye', 'hello', 'thanks', 'please']
if 'hello' in my_list:
    print('True')
else:
    print('False')
for i in range(0, len(my_list) - 1):
    if my_list[i] == 'hello':
        print(i)
        

#Задача 1: Создайте пустой список shopping_list. Добавьте в него элементы:"Milk", "Bread", "Eggs", "Butter".
#Затем удалите последний элемент и выведите этот элемент на экран. Выведите итоговый список.

shopping_list = ["Milk", "Bread", "Eggs", "Butter"]
last_element = shopping_list.pop()
print(last_element)
print(shopping_list)


#Задача 2. Дан список letters = ['a', 'b', 'c', 'd'].
#Любым способом сделайте так, чтобы буква 'x' вставилась на позицию с индексом 2.
#Удалите первый элемент списка.
#Выведите полученный список.

letters = ['a', 'b', 'c', 'd']
letters.insert(2, 'x')
letters.pop(0)
print(letters)


#Задача 3. Дана строка text = "Привет". Сделайте из неё список и посчитайте, сколько в ней гласных букв (а, о, у, ы, э, я, ё, ю, и, е)

text = "Привет"
vowels = 'а, о, у, ы, э, я, ё, ю, и, е'.split(', ')
list_text = list(text)
count = 0
for i in list_text:
    if i in vowels:
        count += 1
print(count)


#Задача 4. Дана строка student_names = "Оля,Маша,Юля,Аня". Добавьте в конец имя "Катя", а на третье место вставьте имя "Света". Удалите все имена, в которых есть буква "л" (упрощенный вариант - сделайте отдельный список с этими именами).
#Выведите итоговый список.

student_names = "Оля,Маша,Юля,Аня"
student_names_list = student_names.split(",")
student_names_list.append("Катя")
student_names_list.insert(2, "Света")
names_without_l = []
for i in student_names_list:
    if "л" not in i:
        names_without_l.append(i)
print(names_without_l)


#Задача 5. Дано предложение phrase = "Python это круто". Нужно унать длину самого длинного слова (упрощенный вариант - найти длину третьего слова просто). Превратите самое длинное слово (упрощенный вариант - все еще третье слово) в список букв и выведите его последнюю букву.

phrase = "Python это круто"
words = phrase.split()
word3 = words[2]
length = len(word3)
print(length)
letters = list(word3)
print(letters)       