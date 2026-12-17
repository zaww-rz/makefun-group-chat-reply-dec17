from main import ENTRY, write_entry


def test_character_limit():
    assert 1 <= len(ENTRY) <= 280


def test_word_limit():
    assert len(ENTRY.split()) <= 25


def test_single_clean_message():
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY


def test_written_file_ends_with_single_newline(tmp_path):
    target = write_entry(tmp_path)
    content = target.read_text(encoding="utf-8")
    assert content == ENTRY + "\n"
    assert content.endswith("\n")
    assert not content.endswith("\n\n")
