from validator import is_valid_texture


def test_normal():
    assert is_valid_texture(1024, 1024)


def test_boundary():
    assert is_valid_texture(2048, 2048)


def test_oversized_height():
    assert not is_valid_texture(1024, 4096)