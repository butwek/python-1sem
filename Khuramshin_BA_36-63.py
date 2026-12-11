# 1 ЗАДАНИЕ
#ввод
user_input = input("Введите число: ")
print("Значение:", user_input, "Тип данных:", type(user_input))

#переводим в целое число
number = int(user_input)
print("Значение:", number, "Тип данных:", type(number))

#переводим в строку обратно
string_again = str(number)
print("Значение:", string_again, "Тип данных:", type(string_again))





#2 ЗАДАНИЕ
num = float(input("Введите число: "))
#если число больше чем 0, то меняем знак на -
if num > 0:
    result = -num
else:
    result = num

print("Результат:", result)




#3 ЗАДАНИЕ
cap = int(input("Вместимость автобуса (cap): "))
on = int(input("Пассажиров внутри (on): "))
wait = int(input("Ожидают посадку (wait): "))

#считаем, сколько свободных мест осталось в автобусе
free_seats = cap - on
#считаем, сколько человек не влезет
left_to_wait = wait - free_seats

#если число отрицательное или 0, то значит места хватило всем
if left_to_wait < 0:
    left_to_wait = 0

print(left_to_wait, "оставшихся пассажиров.")




#4 ЗАДАНИЕ
name = input("Введите ваше имя: ")
print("Привет", name, "!")




#5 ЗАДАНИЕ
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))

product = num1 * num2
print("Произведение чисел равно:", product)
