def test_code(original, new):
    if not new.strip():
        return "FAILED"

    if len(new) < len(original) * 0.5:
        return "FAILED"

    return "PASSED"