
import pytest

from models import Product, Cart


@pytest.fixture
def product():
    return Product("toy", 1000, "This is a toy", 500)

@pytest.fixture
def cart():
    return Cart()

class TestProducts:

    def test_product_check_quantity(self, product):
        assert product.check_quantity(10) is True
        assert product.check_quantity(499) is True
        assert product.check_quantity(501) is False

    def test_product_buy(self, product):
        product.buy(100)
        assert product.quantity == 400

    def test_product_buy_more_than_available(self, product):
        with pytest.raises(ValueError):
            product.buy(555)


class TestCart:
   def test_add_product(selfself, cart, product):
       cart.add_product(product, 7)
       assert cart.products[product] == 7

   def test_remove_some_products(self, cart, product):
        cart.add_product(product, 22)
        cart.remove_product(product, 20)
        assert cart.products[product] == 2

   def test_remove_products_over_quantity(self, cart, product):
       cart.add_product(product, 6)
       cart.remove_product(product, 10)
       assert product not in cart.products

   def test_remove_all_products(self, cart, product):
        cart.add_product(product, 10)
        cart.remove_product(product, 10)
        assert product not in cart.products

   def test_clear(self, cart, product):
       cart.add_product(product, 200)
       cart.clear()
       assert cart.products == {}

   def test_get_total_price(self, cart, product):
       cart.add_product(product, 8)
       assert cart.get_total_price() == 8000

   def test_buy_success(self, cart, product):
       cart.add_product(product, 3)
       cart.buy()
       assert product.quantity == 497
       assert cart.products == {}

   def test_failed_buy(self, cart, product):
       cart.add_product(product, 1500)
       with pytest.raises(ValueError):
        cart.buy()
       assert product.quantity == 500
