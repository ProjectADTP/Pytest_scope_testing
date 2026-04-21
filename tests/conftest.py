import pytest


@pytest.fixture  # Указатель фикстуры
# Тело фикстуры
def authorization():
    # Вызов функции print перед прохождением теста
    print("\nПроизведён вход в систему")
    yield  # Указатель вызова функции print после прохождением теста
    print("\nПроизведён выход из системы")


# Указатель фикстуры c параметром scope имеющим значение 'module'
@pytest.fixture(scope='module')
def print_test_alert():
    # Вызов функции print в начале цепочки тестов
    print('\nНачало тестов')
    yield  # Вызов функции print в конце цепочки тестов
    print('\nЗавершение тестов')


# Указатель фикстуры c параметром scope имеющим значение 'function'
@pytest.fixture(scope='function')
def print_system_alert():
    # Вызов функции print перед базовой фикстурой теста
    print('\nОткрытие страницы')
    yield  # Вызов функции print после базовой фикстуры теста
    print('\nЗакрытие страницы')
