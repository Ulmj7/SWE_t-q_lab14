import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    "email",
    [
        pytest.param("a@b.co", id="basic-address"),
        pytest.param("first.last@example.org", id="dot-in-local-and-domain"),
        pytest.param("a@dept.example.org", id="multiple-domain-dots"),
        pytest.param("a@sub.test.com", id="subdomain-of-blocked-domain"),
    ],
)
def test_valid_email_is_accepted(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        pytest.param("example.org", id="missing-at"),
        pytest.param("a@b@c.com", id="multiple-at-signs"),
        pytest.param("a.b@com", id="dot-only-in-local-part"),
        pytest.param("@b.co", id="empty-local-part"),
        pytest.param("a@test.com", id="blocked-domain"),
    ],
)
def test_invalid_email_is_rejected(email):
    assert is_valid_email(email) is False


def test_email_with_leading_domain_dot_is_accepted():
    # Тайлбар: домэйнд цэг байхыг шаардсан ч цэгийн байрлалыг заагаагүй.
    assert is_valid_email("a@.com") is True


def test_uppercase_spelling_of_blocked_domain_is_accepted():
    # Тайлбар: хориглосон домэйныг спецификацид бичсэн `test.com`-той яг тулгана.
    assert is_valid_email("A@TEST.COM") is True


@pytest.mark.parametrize(
    ("password", "expected"),
    [
        pytest.param("", "weak", id="empty"),
        pytest.param("abcd123", "weak", id="length-7-with-letter-and-digit"),
        pytest.param("abcdefgh", "medium", id="length-8-letters-only"),
        pytest.param("12345678", "medium", id="length-8-digits-only"),
        pytest.param("!@#$%^&*", "medium", id="length-8-symbols-only"),
        pytest.param("abcd1234", "strong", id="length-8-with-letter-and-digit"),
        pytest.param("a1!!!!!!", "strong", id="length-8-with-one-letter-one-digit"),
        pytest.param("abcdefghi", "medium", id="length-9-letters-only"),
        pytest.param("abc123456", "strong", id="length-9-with-letter-and-digit"),
    ],
)
def test_password_strength(password, expected):
    assert password_strength(password) == expected
