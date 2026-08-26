<div align="center">

<h2>🌍 CryptoLayer WordCoder Dictionaries</h2>

<h6>Multilingual dictionaries for CryptoLayer WordCoder byte-to-word encoding</h6>

[![CryptoLayer](https://img.shields.io/badge/CryptoLayer-WordCoder-blue?style=flat-square)](https://github.com/igmunv/cryptolayer)
[![JSON](https://img.shields.io/badge/Format-JSON-orange?style=flat-square)](#dictionary-format)
[![UTF--8](https://img.shields.io/badge/Encoding-UTF--8-green?style=flat-square)](#dictionary-format)

<br>

English • [Русский](README_RU.md)

</div>

## 📖 What is this?

This repository contains dictionaries for the **CryptoLayer WordCoder**.

WordCoder converts every byte into a human-readable word:

```text
0x00 → apple
0x01 → river
0x02 → stone
...
0xFF → cloud
```

For example:

```text
00 01 FF
```

becomes:

```text
apple river cloud
```

> [!NOTE]
> WordCoder is **not encryption**.
>
> It is an additional representation layer used by CryptoLayer for converting encrypted bytes into words.

## 🌐 Available Languages

| Language     | Code | Dictionary                                     |
| ------------ | :--: | ---------------------------------------------- |
| 🇷🇺 Russian   | `ru` | [`short_words_RU.json`](./short_words_RU.json) |
| 🇬🇧 English   | `en` | [`short_words_EN.json`](./short_words_EN.json) |
| 🇩🇪 German    | `de` | [`short_words_DE.json`](./short_words_DE.json) |
| 🇫🇷 French    | `fr` | [`short_words_FR.json`](./short_words_FR.json) |
| 🇪🇸 Spanish   | `es` | [`short_words_ES.json`](./short_words_ES.json) |
| 🇮🇹 Italian   | `it` | [`short_words_IT.json`](./short_words_IT.json) |
| 🇵🇱 Polish    | `pl` | [`short_words_PL.json`](./short_words_PL.json) |
| 🇺🇦 Ukrainian | `uk` | [`short_words_UK.json`](./short_words_UK.json) |
| 🇰🇿 Kazakh    | `kz` | [`short_words_KZ.json`](./short_words_KZ.json) |
| 🇯🇵 Japanese  | `jp` | [`short_words_JP.json`](./short_words_JP.json) |

## ✅ Dictionary Validator

The repository includes:

```text
validate_dicts.py
```

It automatically validates **all JSON dictionaries at once**.

Run:

```bash
python validate_dicts.py .
```

The script recursively finds every `.json` file and checks:

- JSON syntax
- UTF-8 compatibility
- exactly 256 entries
- keys from `0x00` to `0xFF`
- missing or invalid keys
- duplicate words
- empty values
- spaces
- digits
- uppercase characters
- punctuation
- invalid symbols

Example:

```text
✅ short_words_DE.json
✅ short_words_EN.json
✅ short_words_KK.json
❌ short_words_ES.json
   • Duplicate word "casa"
   • Missing key: 0xA4

────────────────────────────────

Checked: 10
Passed:   9
Failed:   1
```

You can also validate a single dictionary:

```bash
python validate_dicts.py short_words_KZ.json
```

### 🔐 Made for the CryptoLayer

[CryptoLayer](https://github.com/igmunv/cryptolayer)

</div>
