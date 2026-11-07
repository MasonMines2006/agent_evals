import textstats


def test_char_count() -> None:
    assert textstats.char_count("abc") == 3


def test_line_count() -> None:
    assert textstats.line_count("a\nb\n") == 2
