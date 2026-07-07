import app

def test_add():
    assert app.add(2, 3) == 5
    assert app.add(-1, 1) == 0
    assert app.add(0, 0) == 0
    print("test_add PASSED ✅")

def test_multiply():
    assert app.multiply(4, 5) == 20
    assert app.multiply(-2, 3) == -6
    assert app.multiply(0, 100) == 0
    print("test_multiply PASSED ✅")

if __name__ == "__main__":
    test_add()
    test_multiply()
    print("All tests passed!")
