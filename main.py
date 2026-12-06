
from collections.abc import Callable


# Список для хранения зарегистрированных пользователей
users: list[dict[str, str]] = []


# ВСПОМОГАТЕЛЬНАЯ ФУНКЦИЯ


def get_word_form(number: int, forms: tuple[str, str, str]) -> str:
    """Выбирает правильную форму слова в зависимости от числа."""

    if 11 <= number % 100 <= 14:
        return forms[2]

    last_digit = number % 10

    if last_digit == 1:
        return forms[0]
    elif 2 <= last_digit <= 4:
        return forms[1]

    return forms[2]


# ЧАСТЬ 1. ПРОСТОЙ ДЕКОРАТОР


def password_checker(func: Callable) -> Callable:
    """Проверяет пароль перед вызовом функции."""

    def wrapper(password: str) -> str:
        """Проверяет пароль и вызывает исходную функцию."""

        if len(password) < 8:
            return "Ошибка: пароль должен содержать не менее 8 символов."

        if not any(char.isdigit() for char in password):
            return "Ошибка: пароль должен содержать хотя бы одну цифру."

        if not any(char.isupper() for char in password):
            return "Ошибка: пароль должен содержать заглавную букву."

        if not any(char.islower() for char in password):
            return "Ошибка: пароль должен содержать строчную букву."

        return func(password)

    return wrapper


# ЧАСТЬ 2. ПЕРВАЯ ФУНКЦИЯ РЕГИСТРАЦИИ


@password_checker
def register_user(password: str) -> str:
    """Выполняет регистрацию пользователя с проверкой пароля."""

    return "Пользователь успешно зарегистрирован!"


# ЧАСТЬ 3. ДЕКОРАТОР С ПАРАМЕТРАМИ


def password_validator(
    min_length: int = 8,
    min_uppercase: int = 1,
    min_lowercase: int = 1,
    min_digits: int = 1,
    min_special_chars: int = 1,
) -> Callable:
    """Создаёт декоратор для проверки пароля по заданным правилам."""

    def decorator(func: Callable) -> Callable:
        """Принимает функцию и создаёт для неё обёртку."""

        def wrapper(username: str, password: str) -> str:
            """Проверяет пароль и вызывает исходную функцию."""

            if len(password) < min_length:
                raise ValueError(
                    f"Пароль должен содержать не менее {min_length} символов."
                )

            if sum(char.isupper() for char in password) < min_uppercase:
                word = get_word_form(
                    min_uppercase,
                    ("заглавной буквы", "заглавных букв", "заглавных букв"),
                )
                raise ValueError(
                    f"Пароль должен содержать не менее {min_uppercase} {word}."
                )

            if sum(char.islower() for char in password) < min_lowercase:
                word = get_word_form(
                    min_lowercase,
                    ("строчной буквы", "строчных букв", "строчных букв"),
                )
                raise ValueError(
                    f"Пароль должен содержать не менее {min_lowercase} {word}."
                )

            if sum(char.isdigit() for char in password) < min_digits:
                word = get_word_form(
                    min_digits,
                    ("цифры", "цифр", "цифр"),
                )
                raise ValueError(
                    f"Пароль должен содержать не менее {min_digits} {word}."
                )

            special_chars = sum(
                not char.isalnum() and not char.isspace()
                for char in password
            )

            if special_chars < min_special_chars:
                word = get_word_form(
                    min_special_chars,
                    ("специального символа", "специальных символов", "специальных символов"),
                )
                raise ValueError(
                    f"Пароль должен содержать не менее "
                    f"{min_special_chars} {word}."
                )

            return func(username, password)

        return wrapper

    return decorator


# ЧАСТЬ 4. ДЕКОРАТОР ДЛЯ ПРОВЕРКИ ИМЕНИ


def username_validator(func: Callable) -> Callable:
    """Проверяет корректность имени пользователя."""

    def wrapper(username: str, password: str) -> str:
        """Проверяет имя и вызывает исходную функцию."""

        if not username:
            raise ValueError("Имя пользователя не должно быть пустым.")

        if any(char.isspace() for char in username):
            raise ValueError(
                "Имя пользователя не должно содержать пробелы."
            )

        return func(username, password)

    return wrapper


# ЧАСТЬ 5. ОСНОВНАЯ ФУНКЦИЯ РЕГИСТРАЦИИ


@password_validator(
    min_length=8,
    min_uppercase=1,
    min_lowercase=1,
    min_digits=1,
    min_special_chars=1,
)
@username_validator
def register_account(username: str, password: str) -> str:
    """Регистрирует пользователя и сохраняет его данные в список."""

    if any(user["username"] == username for user in users):
        raise ValueError("Пользователь с таким именем уже зарегистрирован.")

    users.append(
        {
            "username": username,
            "password": password,
        }
    )

    return "Пользователь зарегистрирован!"


# ЧАСТЬ 6. ПРОВЕРКА РАБОТЫ ПРОГРАММЫ


print("=== ПРОВЕРКА ПРОСТОГО ДЕКОРАТОРА ===")

print(register_user("Abc1!"))
print(register_user("Abcdefgh!"))
print(register_user("abcdefg1!"))
print(register_user("Abcdefg1"))


print("\n=== ПРОВЕРКА РЕГИСТРАЦИИ АККАУНТА ===")


# Успешная регистрация
try:
    print(register_account("ivan", "StrongPass1!"))
except ValueError as error:
    print(f"Ошибка регистрации: {error}")


# Проверка повторной регистрации
try:
    print(register_account("ivan", "StrongPass1!"))
except ValueError as error:
    print(f"Ошибка регистрации: {error}")


# Имя пользователя с пробелом
try:
    print(register_account("ivan petrov", "StrongPass1!"))
except ValueError as error:
    print(f"Ошибка регистрации: {error}")


# Слишком короткий пароль
try:
    print(register_account("petr", "Ab1!"))
except ValueError as error:
    print(f"Ошибка регистрации: {error}")


# Пароль без цифр
try:
    print(register_account("olga", "StrongPass!"))
except ValueError as error:
    print(f"Ошибка регистрации: {error}")


# Пароль без заглавных букв
try:
    print(register_account("maria", "strongpass1!"))
except ValueError as error:
    print(f"Ошибка регистрации: {error}")


# Пароль без специального символа
try:
    print(register_account("alex", "StrongPass1"))
except ValueError as error:
    print(f"Ошибка регистрации: {error}")


# Вывод списка успешно зарегистрированных пользователей
print("\n=== СПИСОК ЗАРЕГИСТРИРОВАННЫХ ПОЛЬЗОВАТЕЛЕЙ ===")
print(users)