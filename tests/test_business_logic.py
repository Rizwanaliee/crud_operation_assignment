from app.utils import normalize_name

def test_normalize_name():
    assert normalize_name(" Hello World ") == "hello-world"
    assert normalize_name("MULTI   SPACE Test") == "multi-space-test"
