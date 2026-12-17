from app.environment import STYLES, lookup_architecture_style


def test_all_six_styles():
    assert len(STYLES) == 6
    for key in STYLES:
        assert lookup_architecture_style(key) == f"{key}: {STYLES[key]}"


def test_normalization():
    assert lookup_architecture_style(" EVENT_DRIVEN ") == lookup_architecture_style("event-driven")


def test_missing():
    assert lookup_architecture_style("microkernel").startswith("NOT_FOUND:")
