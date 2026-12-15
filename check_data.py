#!/usr/bin/env python3
"""Check the Lab 14 synthetic user CSV. Header is on line 1."""

import argparse
import csv
import re
from collections import defaultdict

FIELDS = ("name", "email", "age", "country", "role")
EXPECTED_COUNT = 20
EMAIL = re.compile(r"[^\s@,;]+@[^\s@.,;]+(?:\.[^\s@.,;]+)+")


def check(path):
    issues = []
    by_email = defaultdict(list)
    count = 0

    with open(path, encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        if tuple(next(reader, [])) != FIELDS:
            return ["Мөр 1: баганын толгой name,email,age,country,role байх ёстой"]

        line = reader.line_num + 1
        for fields in reader:
            count += 1
            if len(fields) != len(FIELDS):
                issues.append(f"Мөр {line}: {len(fields)} талбар байна, {len(FIELDS)} байх ёстой")
            row = dict(zip(FIELDS, (field.strip() for field in fields)))
            for field in FIELDS:
                if not row.get(field):
                    issues.append(f"Мөр {line}: {field} хоосон")

            email = row.get("email")
            if email:
                by_email[email].append(line)
                if not EMAIL.fullmatch(email):
                    issues.append(f"Мөр {line}: email={email!r} — формат буруу")

            age = row.get("age")
            if age:
                if not re.fullmatch(r"[0-9]+", age):
                    issues.append(f"Мөр {line}: age={age!r} — бүхэл тоо байх ёстой")
                else:
                    digits = age.lstrip("0")
                    if not digits or len(digits) > 3 or int(digits) >= 120:
                        issues.append(f"Мөр {line}: age={age} — 0 < age < 120 мужаас гадуур")

            line = reader.line_num + 1

    if count != EXPECTED_COUNT:
        issues.insert(0, f"Өгөгдлийн мөрийн тоо: {count}, {EXPECTED_COUNT} байх ёстой")

    for email, lines in by_email.items():
        if len(lines) > 1:
            listing = ", ".join(map(str, lines))
            issues.append(f"Мөр {listing}: {email} давхардсан")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        issues = check(args.csv_file)
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"CSV уншихад алдаа гарлаа: {error}")
        return 2

    for issue in issues:
        print(issue)
    if issues:
        print(f"Нийт {len(issues)} асуудал.")
        return 1
    print(f"{EXPECTED_COUNT} өгөгдлийн мөр, 0 асуудал.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
