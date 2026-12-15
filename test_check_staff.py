"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
import pytest

from check_staff import (
    check_accuracy,
    check_completeness,
    check_consistency,
    check_timeliness,
    check_uniqueness,
    check_validity,
    k_anonymity,
    load,
)


UNITS = {"U01": "Компьютерийн ухааны тэнхим"}


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def codes(findings):
    return [(n, reason.split()[0]) for n, reason in findings]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert codes(check_uniqueness(rows)) == [(3, "U1")]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

def test_u2_reports_only_later_conflicting_id():
    rows = rows_of(row(), row(lastname="Сүх"), row(room="321ү"))
    assert codes(check_uniqueness(rows)) == [(3, "U2")]


def test_u2_allows_same_identity_with_different_record_details():
    assert check_uniqueness(rows_of(row(), row(room="321ү"))) == []


def test_completeness_finds_required_empty_and_all_placeholder_forms():
    rows = rows_of(
        row(email=""),
        row(room=" \t"),
        row(room="-"),
        row(ext_phone="0"),
        row(room="мэдээлэл байхгүй"),
        row(room="мэдээлэл байхгvй"),
    )
    assert codes(check_completeness(rows)) == [
        (2, "C1"), (3, "C2"), (4, "C2"), (5, "C2"), (6, "C2"), (7, "C2"),
    ]


def test_completeness_allows_empty_optional_values():
    assert check_completeness(rows_of(row(), row(ext_phone="", room=""))) == []


@pytest.mark.parametrize(
    ("field", "value", "code"),
    [
        ("staff_id", "S1234", "V1"),
        ("staff_id", "S１２３４５", "V1"),
        ("email", "bold@example", "V2"),
        ("email", "bold@example.edu.", "V2"),
        ("email", "bold@example.edu; alt@example.edu", "V2"),
        ("email", "bold@example.edu,alt@example.edu", "V2"),
        ("email", "bold@example.edu alt@example.edu", "V2"),
        ("ext_phone", "123", "V3"),
        ("room", "321a", "V4"),
        ("room", "321А", "V4"),
        ("room", "321аб", "V4"),
        ("hire_date", "2026-9-01", "V5"),
        ("hire_date", "2026-02-29", "V5"),
        ("hire_date", "2026-09-02", "V6"),
        ("updated_at", "2024/09/01", "V7"),
        ("updated_at", "2024-02-30", "V7"),
    ],
)
def test_validity_finds_invalid_present_values(field, value, code):
    assert codes(check_validity(rows_of(row(**{field: value})))) == [(2, code)]


def test_validity_allows_hire_date_boundary_and_valid_formats():
    rows = rows_of(row(
        staff_id="S00000", email="bold+qa@sub.example.edu", ext_phone="0000",
        room="321ү", hire_date="2026-09-01", updated_at="2024-02-29",
    ))
    assert check_validity(rows) == []


def test_validity_skips_blank_and_placeholder_values():
    rows = rows_of(row(
        staff_id="-", email="", ext_phone="0", room="мэдээлэл байхгvй",
        hire_date=" ", updated_at="мэдээлэл байхгүй",
    ))
    assert check_validity(rows) == []


def test_consistency_finds_latin_lookalikes_spaces_and_unlisted_categories():
    rows = rows_of(row(
        lastname="Бoлд", firstname="Чин Бат ", job_title="Багш ", education="магистр",
    ))
    assert codes(check_consistency(rows)) == [
        (2, "S1"), (2, "S2"), (2, "S3"), (2, "S4"),
    ]


def test_consistency_allows_cyrillic_hyphen_and_listed_categories():
    rows = rows_of(row(
        lastname="Өлзий-Бат", firstname="Сүх", job_title="Дэд профессор", education="Доктор",
    ))
    assert check_consistency(rows) == []


def test_consistency_skips_missing_and_placeholder_values():
    rows = rows_of(row(lastname="", firstname=" ", job_title="0", education="-"))
    assert check_consistency(rows) == []


def test_accuracy_finds_unknown_unit_and_inexact_name():
    rows = rows_of(row(unit_id="U99"), row(unit_name="Компьютерийн ухааны тэнхим "))
    assert codes(check_accuracy(rows, UNITS)) == [(2, "A1"), (3, "A2")]


def test_accuracy_allows_exact_reference_and_skips_missing_values():
    rows = rows_of(row(), row(unit_id="-"), row(unit_name=""))
    assert check_accuracy(rows, UNITS) == []


def test_timeliness_finds_one_day_before_cutoff():
    assert codes(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == [(2, "T1")]


def test_timeliness_allows_cutoff_and_skips_non_dates():
    rows = rows_of(
        row(updated_at="2024-09-01"), row(updated_at="2024-09-02"),
        row(updated_at="2026-09-02"), row(updated_at="2024-02-30"),
        row(updated_at="2024/09/01"), row(updated_at="0"), row(updated_at=""),
    )
    assert check_timeliness(rows) == []


def test_k_anonymity_counts_exact_combinations_of_all_three_columns():
    rows = rows_of(
        row(),
        row(staff_id="S10002", firstname="Сүх"),
        row(unit_id="U02"),
        row(job_title="Профессор"),
        row(education="Магистр "),
    )
    assert k_anonymity(rows) == [4, 5, 6]


def test_k_anonymity_has_no_singletons_when_all_combinations_repeat():
    assert k_anonymity(rows_of(row(), row())) == []
    assert k_anonymity([]) == []


def test_load_uses_physical_line_numbers_for_quoted_values_and_blank_lines(tmp_path):
    path = tmp_path / "staff.csv"
    path.write_text('staff_id,lastname\nS10001,"Бат\nБаяр"\n\nS10002,Сүх\n', encoding="utf-8")
    assert load(path) == [
        (2, {"staff_id": "S10001", "lastname": "Бат\nБаяр"}),
        (5, {"staff_id": "S10002", "lastname": "Сүх"}),
    ]
