name_user = input("Привет тебе, странник. Как тебя зовут? ")
print(f"Мне приятно знать твоё имя, {name_user}. Самое время отправляться в путешествие!")
one_artifact = False
two_artifact = False
three_artifact = False
points = 0
print(f"""{name_user}, ты начинаешь игру с {points} очков. В ходе игры ты будешь получать очки, за которые ты сможешь приобрести интересные вещи и артефакты, которые помогут тебе достичь победы.

За каждый правильный ответ ты будешь получать очки:
за правильный ответ на 1-ое задание: 10 очков
за правильный ответ на 2-ое задание: 20 очков
за правильный ответ на 3-ье задание: 30 очков
""")
print("Первый вопрос: У какого слона нет носа?")
answer_one = input("Введите ответ: ")

if answer_one == "у шахматного":
    points += 10
    print(f"Не знаю подсмотрел ты или отгадал, но ты прав. Ты получаешь 10 очков и первый артефакт! Количество твоих очков: {points}\n")
    one_artifact = True
else:
    print(f"К сожалению ты ответил неправильно. Ты не получаешь артефакт и 10 очков. Количество твоих очков: {points}\n")
print("Второй вопрос: Что принадлежит тебе, но используют его другие?")
answer_two = input("Введите ответ: ")

if answer_two == "имя":
    points += 20
    print(f"Молодец, ты абсолютно прав! Ты получаешь 20 очков и второй артефакт! Количество твоих очков: {points}\n")
    two_artifact = True
else:
    print(f"К сожалению ты ответил неправильно. Ты не получаешь артефакт и 20 очков. Количество твоих очков: {points}\n")
print("Третий вопрос: Чем больше из нее берешь, тем больше она становится. Что это?")
answer_three = input("Введите ответ: ")
if answer_three == "яма":
    points += 30
    print(f"Чудесно! Ты ответил на самый сложный вопрос правильно! Ты получаешь 30 очков и третий артефакт! Количество твоих очков: {points}\n")
    three_artifact = True
else:
    print(f"К сожалению ты ответил неправильно. Ты не получаешь артефакт и 30 очков. Количество твоих очков: {points}\n")
print("""Ты завершил испытание. Можешь купить себе в магазине что нибудь одно:

1. Молодильное яблоко: 13 points
2. Волшебный клубок: 27 points
3. Мороженое: 14 points
4. Ковёр-самолёт: 30 points
5. Пропустить""")
product = input("Введите цифру: ")
if product == "1":
    if points >= 13:
        print("Ты получаешь молодильное яблоко")
        points -= 13
    else:
        print("Недостаточно средств")
elif product == "2":
    if points >= 27:
        print("Ты получаешь волшебный клубок")
        points -= 27
    else:
        print("Недостаточно средств")
elif product == "3":
    if points >= 14:
        print("Ты получаешь мороженое")
        points -= 14
    else:
        print("Недостаточно средств")
elif product == "4":
    if points >= 30:
        print("Ты получаешь ковёр-самолёт")
        points -= 30
    else:
        print("Недостаточно средств")
elif product == "5":
    print("Ты пропустил магазин.")
else:
    print("Я тебя не понимаю. Магазин будет пропущен.")

if one_artifact == True and two_artifact == True and three_artifact == True:
    print(f"Поздравляю, ты победил! Счёт: {points} очков.")
elif one_artifact == True and two_artifact == True and three_artifact == False:
    print(f"К сожалению, ты не нашёл третий артефакт. Счёт: {points} очков.")
elif one_artifact == True and two_artifact == False and three_artifact == True:
    print(f"К сожалению, ты не нашёл второй артефакт. Счёт: {points} очков.")
elif one_artifact == False and two_artifact == True and three_artifact == True:
    print(f"К сожалению, ты не нашёл первый артефакт. Счёт: {points} очков.")
elif one_artifact == True or two_artifact == True or three_artifact == True:
    print(f"К сожалению, ты нашёл только один артефакт. Счёт: {points} очков.")
else:
    print(f"К сожалению ты не нашёл ни один артефакт. Счёт: {points} очков.")