from hello import greet,add
def test_greet(): assert greet("Akshitha") == "Hello, Akshitha!"
def test_add():
    print("Adding Vaues...")
    assert add(2, 3) == 5