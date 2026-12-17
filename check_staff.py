#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date
from unicodedata import name as unicode_name

AS_OF = date(2026, 9, 1)
STALE_BEFORE = date(AS_OF.year - 2, AS_OF.month, AS_OF.day)
REQUIRED = (
    "staff_id", "lastname", "firstname", "unit_id", "unit_name",
    "job_title", "education", "email", "hire_date", "updated_at",
)
OPTIONAL = ("ext_phone", "room")
PLACEHOLDERS = {"-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"}
JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
    "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч",
    "Инженер", "Менежер",
}
EDUCATION_LEVELS = {"Бакалавр", "Магистр", "Доктор"}
EMAIL_PATTERN = re.compile(r"[^@,;\s]+@[^@.,;\s]+(?:\.[^@.,;\s]+)+")


def has_value(value):
    return value is not None and bool(value.strip()) and value.strip() not in PLACEHOLDERS


def parse_date(value):
    if not has_value(value) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def is_cyrillic_letter(char):
    return char.isalpha() and unicode_name(char, "").startswith("CYRILLIC ")


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        fields = next(reader, [])
        rows = []
        start_line = reader.line_num + 1
        for values in reader:
            if values:
                rows.append((start_line, dict(zip(fields, values))))
            start_line = reader.line_num + 1
        return rows


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    found = []
    seen_rows = set()
    first_identity_by_id = {}
    for n, r in rows:
        key = frozenset(r.items())
        if key in seen_rows:
            found.append((n, "U1 яг ижил мөр"))
        seen_rows.add(key)

        staff_id = r.get("staff_id")
        identity = r.get("lastname"), r.get("firstname")
        if has_value(staff_id) and all(map(has_value, identity)):
            first_identity = first_identity_by_id.setdefault(staff_id, identity)
            if identity != first_identity:
                found.append((n, "U2 staff_id анхны бүртгэлээс өөр овог эсвэл нэртэй"))
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    found = []
    for n, r in rows:
        for field in REQUIRED:
            if r.get(field) in (None, ""):
                found.append((n, f"C1 {field} хоосон"))
        for field in REQUIRED + OPTIONAL:
            value = r.get(field)
            if value and not has_value(value):
                found.append((n, f"C2 {field} орлуулагч утгатай"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []
    for n, r in rows:
        staff_id = r.get("staff_id")
        if has_value(staff_id) and not re.fullmatch(r"S[0-9]{5}", staff_id):
            found.append((n, "V1 staff_id нь S ба 5 оронтой байх ёстой"))

        email = r.get("email")
        if has_value(email) and not EMAIL_PATTERN.fullmatch(email):
            found.append((n, "V2 email нь локал@домэйн.tld хэлбэртэй нэг хаяг байх ёстой"))

        phone = r.get("ext_phone")
        if has_value(phone) and not re.fullmatch(r"[0-9]{4}", phone):
            found.append((n, "V3 ext_phone нь яг 4 оронтой байх ёстой"))

        room = r.get("room")
        if has_value(room):
            suffix = room[3:]
            if not re.fullmatch(r"[0-9]{3}", room[:3]) or (
                suffix and (len(suffix) != 1 or not suffix.islower() or not is_cyrillic_letter(suffix))
            ):
                found.append((n, "V4 room нь 3 орон, араас нь нэг жижиг кирилл үсэг байж болно"))

        hire = r.get("hire_date")
        if has_value(hire):
            hired_on = parse_date(hire)
            if hired_on is None:
                found.append((n, "V5 hire_date нь хүчинтэй YYYY-MM-DD огноо байх ёстой"))
            elif hired_on > AS_OF:
                found.append((n, f"V6 hire_date нь {AS_OF}-ээс хойш байна"))

        updated = r.get("updated_at")
        if has_value(updated) and parse_date(updated) is None:
            found.append((n, "V7 updated_at нь хүчинтэй YYYY-MM-DD огноо байх ёстой"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []
    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r.get(field)
            if not has_value(value):
                continue
            if any(ch != "-" and not ch.isspace() and not is_cyrillic_letter(ch) for ch in value):
                found.append((n, f"S1 {field} зөвшөөрөөгүй тэмдэгттэй"))
            if any(ch.isspace() for ch in value):
                found.append((n, f"S2 {field} зайтай"))
        job_title = r.get("job_title")
        if has_value(job_title) and job_title not in JOB_TITLES:
            found.append((n, "S3 job_title зөвшөөрсөн жагсаалтад байхгүй"))
        education = r.get("education")
        if has_value(education) and education not in EDUCATION_LEVELS:
            found.append((n, "S4 education зөвшөөрсөн бичлэгтэй таарахгүй"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, r in rows:
        unit_id = r.get("unit_id")
        if not has_value(unit_id):
            continue
        if unit_id not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))
        else:
            unit_name = r.get("unit_name")
            if has_value(unit_name) and unit_name != units[unit_id]:
                found.append((n, "A2 unit_name лавлах дахь нэртэй яг таарахгүй"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    found = []
    for n, r in rows:
        updated_on = parse_date(r.get("updated_at"))
        if updated_on is not None and updated_on < STALE_BEFORE:
            found.append((n, f"T1 updated_at нь {STALE_BEFORE}-ээс өмнөх огноо"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    combinations = [(n, tuple(r.get(field) for field in qi)) for n, r in rows]
    counts = Counter(key for _, key in combinations)
    return [n for n, key in combinations if counts[key] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        score = 100 * (total - b) / total if total else 100
        print(f"{dim:<14}{b:>15}{score:>8.1f}%")
    singletons = k_anonymity(rows)
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(singletons)}")
    if singletons:
        print("  Мөрүүд: " + ", ".join(map(str, singletons)))
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
