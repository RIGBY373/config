import sys
import argparse
import os
from typing import Dict, Any


class Config:
    def __init__(self, package: str, repository: str, mode: str, output_ascii: bool):
        self.package = package
        self.repository = repository
        self.mode = mode
        self.output_ascii = output_ascii


def output_config(config: Dict[str, Any]) -> bool:
    """Вывод всех параметров конфигурации в формате ключ-значение"""
    required_params = ['package', 'repository', 'mode', 'output_ascii']

    # Проверка наличия всех обязательных параметров
    missing_params = [param for param in required_params if param not in config]
    if missing_params:
        print(f"Отсутствуют обязательные параметры: {', '.join(missing_params)}")
        return False

    # Вывод всех параметров
    print("Параметры конфигурации:")
    for param in required_params:
        value = config[param]
        print(f"  {param}: {value}")

    return True


def validate_config(config: Dict[str, Any]) -> bool:
    """Валидация параметров конфигурации"""
    try:
        # Проверка обязательных параметров
        if not config.get('package'):
            print("Ошибка: не указано имя анализируемого пакета")
            return False

        if not config.get('repository'):
            print("Ошибка: не указан URL-адрес репозитория или путь к файлу")
            return False

        # Валидация режима работы
        valid_modes = ['test', 'production', 'debug']
        if config.get('mode') and config['mode'] not in valid_modes:
            print(
                f"Ошибка: недопустимый режим работы '{config['mode']}'. Допустимые значения: {', '.join(valid_modes)}")
            return False

        # Валидация output_ascii
        output_ascii = config.get('output_ascii')
        if output_ascii is None:
            print("Ошибка: параметр 'output_ascii' должен быть указан")
            return False

        return True

    except Exception as e:
        print(f"Ошибка валидации конфигурации: {e}")
        return False


def parse_arguments():
    """Парсинг аргументов командной строки"""
    parser = argparse.ArgumentParser(
        description='Инструмент визуализации графа зависимостей для менеджера пакетов Alpine Linux (apk)'
    )

    parser.add_argument(
        '--package',
        required=True,
        help='Имя анализируемого пакета'
    )

    parser.add_argument(
        '--repository',
        required=True,
        help='URL-адрес репозитория или путь к файлу тестового репозитория'
    )

    parser.add_argument(
        '--mode',
        required=True,
        choices=['test', 'production', 'debug'],
        help='Режим работы с тестовым репозиторием'
    )

    parser.add_argument(
        '--output_ascii',
        action='store_true',
        help='Режим вывода зависимостей в формате ASCII-дерева'
    )

    return parser.parse_args()


def main():
    """Основная функция приложения"""
    try:
        # Показываем текущую рабочую директорию
        current_dir = os.getcwd()
        script_dir = os.path.dirname(os.path.abspath(__file__))
        print(f"Текущая директория: {current_dir}")
        print(f"Директория скрипта: {script_dir}")
        print()

        # Парсинг аргументов командной строки
        args = parse_arguments()

        # Создание конфигурации
        config_data = {
            'package': args.package,
            'repository': args.repository,
            'mode': args.mode,
            'output_ascii': args.output_ascii
        }

        # Валидация конфигурации
        if not validate_config(config_data):
            print("Ошибка валидации конфигурации")
            sys.exit(1)

        # Вывод параметров (требование этапа)
        print("=" * 50)
        if not output_config(config_data):
            sys.exit(1)
        print("=" * 50)

        print("Конфигурация успешно загружена. Приложение готово к работе.")

        # Здесь будет продолжение для следующих этапов
        print("\nДальнейшая функциональность будет реализована в следующих этапах:")
        print("Этап 2: Сбор данных для пакетов Alpine Linux (apk)")
        print("Этап 3: Основные операции с алгоритмом BFS без рекурсии")
        print("Этап 4: Дополнительные операции (обратные зависимости)")
        print("Этап 5: Визуализация с использованием PlantUML и ASCII-деревьев")

    except Exception as e:
        print(f"Критическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()