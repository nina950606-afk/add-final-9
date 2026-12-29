import config


def test_categories_end_with_other():
    assert config.CATEGORIES[-1] == "其他"
