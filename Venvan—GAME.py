import random
import os

SAVE_FILE = "save.txt"


def load_score():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r") as f:
                return int(f.read())
        except:
            return 0
    return 0


def save_score(score):
    with open(SAVE_FILE, "w") as f:
        f.write(str(score))


def menu():
    print("\n=== МЕНЮ ===")
    print("1 — новая игра")
    print("2 — продолжить (показать рекорд)")
    print("3 — выход")
    return input("Выбери: ")


def choose_level():
    print("\nВыбери сложность:")
    print("1 — легко (1-10, 5 попыток)")
    print("2 — нормально (1-50, 7 попыток)")
    print("3 — сложно (1-100, 10 попыток)")

    level = input("Твой выбор: ")

    if level == "1":
        return 10, 5
    elif level == "2":
        return 50, 7
    else:
        return 100, 10


def play_game():
    max_num, tries = choose_level()
    secret = random.randint(1, max_num)

    print(f"\nЯ загадал число от 1 до {max_num}")
    print(f"У тебя {tries} попыток!")

    while tries > 0:
        try:
            number = int(input("Введи число: "))
        except:
            print("Это не число!")
            continue

        if number == secret:
            score = tries * 10
            print("🎉 Ты угадал!")
            print("Очки:", score)

            best = load_score()
            if score > best:
                print("🔥 Новый рекорд!")
                save_score(score)
            else:
                print("Текущий рекорд:", best)
            return

        elif number < secret:
            print("Моё число БОЛЬШЕ")
        else:
            print("Моё число МЕНЬШЕ")

        tries -= 1
        print("Осталось попыток:", tries)

    print("💀 Ты проиграл")
    print("Загаданное число было:", secret)


# === ГЛАВНЫЙ ЦИКЛ ===
while True:
    choice = menu()

    if choice == "1":
        play_game()
    elif choice == "2":
        print("🏆 Текущий рекорд:", load_score())
    elif choice == "3":
        print("Спасибо за игру <3")
        break
    else:
        print("Неверный выбор")
