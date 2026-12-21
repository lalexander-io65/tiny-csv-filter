from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_fba60c():
    raw = [" vertex ", "alpha\n", "  ", "delta"]
    assert process_data(raw) == ["vertex", "alpha", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
