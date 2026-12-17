# Ажил 2 — спецификацид тулгуурласан pytest тест

- AI туслах — Codex
- Загвар — OpenAI gpt-6.2-sol
- Огноо — 2026-12-15

## AI-д өгсөн prompt

```text
Lab14 Ажил 2. Read lab14-ai-qa/validators.py in full; its docstring is normative. Generate baseline pytest tests in lab14-ai-qa/tests_ai/test_validators.py: when code disagrees, test specification, including the three explicit discrepancies, valid and invalid cases, password boundaries. For ambiguous a@.com and A@TEST.COM, choose and document interpretations. Record exact prompt, actual model/date and AI response/assumptions in lab14-ai-qa/prompts/ajil2.md. Do not edit validators.py, run commands other than file reads/writes, or commit. Notify lead when the test draft is ready; leave code-only experiment to lead.
```

Prompt-д заасан `validators.py`-г docstring болон хэрэгжүүлэлттэй нь бүтнээр уншсан. Доорх нь тест бичих үеийн файл юм.

```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

## AI-ийн хариултын гол хэсэг

AI-ийн үүсгэсэн 20 кейсийг [tests_ai/test_validators.py](../tests_ai/test_validators.py)-д хадгалсан. И-мэйлийн тестүүд хүчинтэй хаяг, `@`-гүй хаяг, хориглосон домэйн болон доорх гурван зөрүүг шалгана. Нууц үгийн тестүүд хоосон утга, 7, 8, 9 тэмдэгтийн урт, үсэг болон тоо байгаа эсэхээр `weak`, `medium`, `strong` ангиллыг шалгана.

| Кейс | Хүлээгдэх үр дүн | Одоогийн кодоос уншсан үр дүн | Үндэслэл |
| --- | --- | --- | --- |
| `a@b@c.com` | `False` | `True` | Спецификацид яг нэг `@` шаардсан. |
| `a.b@com` | `False` | `True` | Цэг нь `@`-ийн дараах хэсэгт байх ёстой. |
| `@b.co` | `False` | `True` | `@`-ийн өмнөх хэсэг хоосон байна. |

Эдгээр гурван кейс анхны код дээр унахаар харагдаж байна. Хүснэгтийн утгуудыг код уншиж дүгнэсэн бөгөөд pytest ажиллуулаагүй.

## Тодорхойгүй шаардлагад сонгосон тайлбар

| Кейс | Хүлээгдэх үр дүн | Сонгосон тайлбар |
| --- | --- | --- |
| `a@.com` | `True` | Домэйнд дор хаяж нэг цэг байна. Спецификаци цэгийн байрлал болон цэгийн хоёр талын утгыг заагаагүй тул цэг байгааг шалгах дүрмийг хэрэглэв. |
| `A@TEST.COM` | `True` | Спецификаци том, жижиг үсгийг адилтгах эсэхийг заагаагүй тул хоригийг `test.com` гэсэн яг тэр бичлэгт хэрэглэв. Том, жижиг үсгийг адилтгавал энэ кейсийн хүлээлт `False` болно. |

## Зөвхөн код өгсөн туршилт

- Туслах — Codex (Orca worker)
- Загвар: gpt-6.2-sol
- Огноо: 2026-12-15
- Үүсгэсэн тест: [test_validators_code_only.py](../tests_ai_code_only/test_validators_code_only.py)

### Exact prompt

Generate pytest regression tests from ONLY the two implementations copied below. Don't read any other files or infer external requirements. Record exact prompt and your original rationale in lab14-ai-qa/.code-only-prompt.md and tests in lab14-ai-qa/tests_ai_code_only/test_validators_code_only.py. Tests should import validators. Do not commit or modify anything else.

```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

## Original rationale

- For `is_valid_email`, cover missing `@`, the rejected suffix, and accepted inputs. Inputs with uppercase letters or a trailing space in the suffix region pin down the literal comparison. An input containing `@test.com` before the end checks the suffix position. A bare `@` and an address with two `@` characters capture how the initial containment check behaves.
- For `password_strength`, use a seven-character mixed password to exercise the length check before character classification. At length eight, cover all four combinations of digit and letter presence. A longer mixed password checks that the threshold continues to permit `strong` above eight. Unicode examples pin down the use of `str.isdigit()` and `str.isalpha()`.

## Давтан шалгалт — 2026-12-17

Python 3.14.10, pytest 9.2.0 орчинд хоёр багцыг тус тусад нь ажиллуулав. Анхны хувилбарыг шалгахдаа дээр хадгалсан Starter кодыг тухайн pytest процессын `validators` модуль болгон ачаалсан. Засварласан хувилбарын шалгалтад репозиторын `validators.py`-г ашигласан.

| Тестийн багц | Starter | Засварласан код |
| --- | --- | --- |
| Спецификацитай `tests_ai/test_validators.py` | 17 амжилттай, 3 унасан | 20 амжилттай |
| Зөвхөн кодоор гаргасан `tests_ai_code_only/test_validators_code_only.py` | 20 амжилттай | 18 амжилттай, 2 унасан |

Starter дээр унасан гурван кейс нь `a@b@c.com`, `a.b@com`, `@b.co` байлаа. И-мэйлд нэг `@` шаардах, локал хэсэг хоосон эсэхийг шалгах, домэйн хэсэгт цэг шаардах гэсэн засваруудыг тус бүр баталсан. Кодод тулгуурласан тестийн `@` болон `alice@@example.com` кейсүүд Starter-ийн хүлээлтээр `True` гэж үзсэн тул засварын дараа унасан. Энэ хоёр хүлээлт docstring-ийн шаардлагатай зөрсөн. Нууц үгийн кейсүүд хоёр хувилбарт амжилттай байсан.
