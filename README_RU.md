<div align="center">

<h2>🌍 Словари CryptoLayer WordCoder</h2>

<h6>Многоязычные словари для преобразования байтов в слова с помощью CryptoLayer WordCoder</h6>

[![CryptoLayer](https://img.shields.io/badge/CryptoLayer-WordCoder-blue?style=flat-square)](https://github.com/igmunv/cryptolayer)
[![JSON](https://img.shields.io/badge/Формат-JSON-orange?style=flat-square)](#формат-словаря)
[![UTF--8](https://img.shields.io/badge/Кодировка-UTF--8-green?style=flat-square)](#формат-словаря)

<br>

[English](README.md) • Русский

</div>

## 📖 Что это?

Этот репозиторий содержит словари для **CryptoLayer WordCoder**.

WordCoder преобразует каждый байт в обычное читаемое слово:

```text
0x00 → яблоко
0x01 → река
0x02 → камень
...
0xFF → облако
```

Например:

```text
00 01 FF
```

превращается в:

```text
яблоко река облако
```

> [!NOTE]
> WordCoder — **это не шифрование**.
>
> Это дополнительный слой представления данных, используемый CryptoLayer для преобразования уже зашифрованных байтов в слова.

## 🌐 Доступные языки

| Язык           | Код  | Словарь                                        |
| -------------- | :--: | ---------------------------------------------- |
| 🇷🇺 Русский     | `ru` | [`short_words_RU.json`](./short_words_RU.json) |
| 🇬🇧 Английский  | `en` | [`short_words_EN.json`](./short_words_EN.json) |
| 🇩🇪 Немецкий    | `de` | [`short_words_DE.json`](./short_words_DE.json) |
| 🇫🇷 Французский | `fr` | [`short_words_FR.json`](./short_words_FR.json) |
| 🇪🇸 Испанский   | `es` | [`short_words_ES.json`](./short_words_ES.json) |
| 🇮🇹 Итальянский | `it` | [`short_words_IT.json`](./short_words_IT.json) |
| 🇵🇱 Польский    | `pl` | [`short_words_PL.json`](./short_words_PL.json) |
| 🇺🇦 Украинский  | `uk` | [`short_words_UK.json`](./short_words_UK.json) |
| 🇰🇿 Казахский   | `kk` | [`short_words_KZ.json`](./short_words_KZ.json) |
| 🇯🇵 Японский    | `ja` | [`short_words_JP.json`](./short_words_JP.json) |

## ✅ Проверка словарей

В репозитории находится:

```text
validate_dicts.py
```

Он автоматически проверяет **все JSON-словари сразу**.

Запуск:

```bash
python validate_dicts.py .
```

Скрипт рекурсивно находит все `.json` файлы и проверяет:

- корректность JSON
- совместимость с UTF-8
- ровно 256 записей
- ключи от `0x00` до `0xFF`
- отсутствующие или неправильные ключи
- повторяющиеся слова
- пустые значения
- пробелы
- цифры
- заглавные буквы
- пунктуацию
- недопустимые символы

Пример:

```text
✅ short_words_DE.json
✅ short_words_EN.json
✅ short_words_KK.json
❌ short_words_ES.json
   • Повторяющееся слово "casa"
   • Отсутствует ключ: 0xA4

────────────────────────────────

Проверено: 10
Успешно:   9
С ошибками: 1
```

Также можно проверить только один словарь:

```bash
python validate_dicts.py short_words_KZ.json
```

<div align="center">

### 🔐 Создано для CryptoLayer

[CryptoLayer](https://github.com/igmunv/cryptolayer)

</div>
