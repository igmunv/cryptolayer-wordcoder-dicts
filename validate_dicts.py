import json
import sys
from pathlib import Path


EXPECTED_KEYS = [f"0x{i:02X}" for i in range(256)]


def validate_dictionary(path: Path) -> list[str]:
    errors = []

    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except UnicodeDecodeError:
        return ["Файл должен быть в UTF-8"]
    except json.JSONDecodeError as e:
        return [
            f"Невалидный JSON: строка {e.lineno}, "
            f"столбец {e.colno}: {e.msg}"
        ]
    except Exception as e:
        return [f"Не удалось прочитать файл: {e}"]

    if not isinstance(data, dict):
        return ["Корневой элемент JSON должен быть объектом {...}"]

    if len(data) != 256:
        errors.append(
            f"Должно быть ровно 256 записей, найдено: {len(data)}"
        )

    actual_keys = list(data.keys())
    actual_key_set = set(actual_keys)
    expected_key_set = set(EXPECTED_KEYS)

    missing = sorted(
        expected_key_set - actual_key_set,
        key=lambda x: int(x[2:], 16)
    )

    if missing:
        errors.append(
            "Отсутствуют ключи: " + ", ".join(missing)
        )

    extra = sorted(actual_key_set - expected_key_set)

    if extra:
        errors.append(
            "Лишние/неправильные ключи: " + ", ".join(extra)
        )

    if actual_keys != EXPECTED_KEYS:
        if actual_key_set == expected_key_set:
            errors.append(
                "Ключи находятся не в правильном порядке "
                "(должны идти 0x00 ... 0xFF)"
            )

    words = []
    word_locations = {}

    for key, value in data.items():

        if not isinstance(value, str):
            errors.append(
                f"{key}: значение должно быть строкой, "
                f"получено {type(value).__name__}"
            )
            continue

        if not value:
            errors.append(f"{key}: пустое значение")
            continue

        if value != value.strip():
            errors.append(
                f'{key}: слово содержит пробелы в начале/конце: "{value}"'
            )

        if any(char.isspace() for char in value):
            errors.append(
                f'{key}: значение должно быть одним словом: "{value}"'
            )

        if value != value.lower():
            errors.append(
                f'{key}: слово должно быть в нижнем регистре: "{value}"'
            )

        if any(char.isdigit() for char in value):
            errors.append(
                f'{key}: слово содержит цифры: "{value}"'
            )

        if "-" in value or "‐" in value or "-" in value or "–" in value:
            errors.append(
                f'{key}: слово содержит дефис: "{value}"'
            )

        if "'" in value or "’" in value or "`" in value:
            errors.append(
                f'{key}: слово содержит апостроф: "{value}"'
            )

        if not value.isalpha():
            errors.append(
                f'{key}: слово содержит не только буквы: "{value}"'
            )

        words.append(value)

        normalized = value.casefold()

        if normalized in word_locations:
            previous_key = word_locations[normalized]

            errors.append(
                f'{key}: дубликат слова "{value}" '
                f"(уже используется в {previous_key})"
            )
        else:
            word_locations[normalized] = key

    if len(words) == 256:
        unique_words = {word.casefold() for word in words}

        if len(unique_words) != 256:
            errors.append(
                f"Уникальных слов: {len(unique_words)}, должно быть 256"
            )

    return errors


def main():

    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")

    if not root.exists():
        print(f"❌ Путь не существует: {root}")
        sys.exit(1)

    if root.is_file():
        json_files = [root] if root.suffix.lower() == ".json" else []
    else:
        # Рекурсивный поиск
        json_files = sorted(root.rglob("*.json"))

    if not json_files:
        print(f"⚠️ JSON-файлы не найдены: {root}")
        sys.exit(1)

    print(f"Найдено JSON-файлов: {len(json_files)}")
    print("=" * 70)

    failed = 0
    passed = 0

    for path in json_files:
        errors = validate_dictionary(path)

        if errors:
            failed += 1

            print(f"\n❌ {path}")

            for error in errors:
                print(f"   • {error}")
        else:
            passed += 1
            print(f"✅ {path}")

    print("\n" + "=" * 70)
    print(f"Проверено: {len(json_files)}")
    print(f"Успешно:   {passed}")
    print(f"С ошибками: {failed}")

    if failed:
        sys.exit(1)

    print("\nВсе словари корректны.")
    sys.exit(0)


if __name__ == "__main__":
    main()