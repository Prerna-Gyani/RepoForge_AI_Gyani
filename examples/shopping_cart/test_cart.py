from cart import subtotal

def test_subtotal():
    assert subtotal([{'price': 10, 'quantity': 2}]) == 20
