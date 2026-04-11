from app import suma

def test_suma_positivos():
    assert suma(2,2) == 4

def test_suma_negativos():
    assert suma(2,-2) == 0