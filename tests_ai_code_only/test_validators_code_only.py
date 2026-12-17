import pytest

import validators


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("", False),
        ("example.com", False),
        ("alice@test.com", False),
        ("@test.com", False),
        ("alice@example.com", True),
        ("alice@TEST.COM", True),
        ("alice@test.com ", True),
        ("alice@test.com.example", True),
        ("@", True),
        ("alice@@example.com", True),
    ],
)
def test_is_valid_email(email, expected):
    assert validators.is_valid_email(email) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [
        ("", "weak"),
        ("abc1234", "weak"),
        ("abc12345", "strong"),
        ("abc123456", "strong"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("!@#$%^&*", "medium"),
        ("a²!!!!!!", "strong"),
        ("é1!!!!!!", "strong"),
        ("a½!!!!!!", "medium"),
    ],
)
def test_password_strength(password, expected):
    assert validators.password_strength(password) == expected
