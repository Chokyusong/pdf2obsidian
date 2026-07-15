from pdf2obsidian.core.pdf_processor import (
    _table_needs_image_fallback,
    _table_to_markdown,
)


def test_table_to_markdown_escapes_cell_content() -> None:
    markdown = _table_to_markdown(
        [["A|B", "line1\nline2"], ["x", "y"]]
    )

    assert "A\\|B" in markdown
    assert "line1<br>line2" in markdown


def test_irregular_table_needs_image_fallback() -> None:
    assert _table_needs_image_fallback([]) is True
    assert _table_needs_image_fallback([["a", None]]) is True
    assert _table_needs_image_fallback([["a", "b"], ["c"]]) is True
    assert _table_needs_image_fallback([["a", "b"], ["c", "d"]]) is False
