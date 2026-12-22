from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_f9f0ab():
    raw = [" nord ", "beacon\n", "  ", "relay"]
    assert process_data(raw) == ["nord", "beacon", "relay"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
