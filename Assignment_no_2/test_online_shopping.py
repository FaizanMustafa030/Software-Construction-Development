

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import Mock

from online_shopping import (
    CardPayment, CashPayment, Checkout, DigitalProduct, Order,
    PaymentMethod, PhysicalProduct,
)


class ShoppingTests(unittest.TestCase):
    def setUp(self):
        self.keyboard = PhysicalProduct("Keyboard", 2500, 200)
        self.ebook = DigitalProduct("Python E-book", 800)
        self.order = Order("TEST-1", "Test Customer")
        self.order.add_product(self.keyboard)
        self.order.add_product(self.ebook)

    def checkout(self, payment, order=None):
        with redirect_stdout(io.StringIO()):
            return Checkout(order or self.order, payment).process()

    def test_mixed_product_prices_and_total(self):
        self.assertEqual(self.keyboard.get_price(), 2700)
        self.assertEqual(self.ebook.get_price(), 800)
        self.assertEqual(self.order.total(), 3500)

    def test_quantity_includes_shipping_per_unit(self):
        order = Order("TEST-2", "Test Customer")
        order.add_product(self.keyboard, 2)
        order.add_product(self.ebook)
        self.assertEqual(order.total(), 6200)

    def test_card_checkout_marks_order_paid(self):
        self.assertTrue(self.checkout(CardPayment("4242")))
        self.assertTrue(self.order.paid)

    def test_cash_checkout_returns_correct_change(self):
        output = io.StringIO()
        with redirect_stdout(output):
            result = Checkout(self.order, CashPayment(4000)).process()
        self.assertTrue(result)
        self.assertTrue(self.order.paid)
        self.assertIn("Change returned: PKR 500.00", output.getvalue())

    def test_insufficient_cash_leaves_order_unpaid_then_allows_retry(self):
        self.assertFalse(self.checkout(CashPayment(3000)))
        self.assertFalse(self.order.paid)
        self.assertTrue(self.checkout(CashPayment(3500)))

    def test_empty_order_does_not_invoke_payment(self):
        empty_order = Order("EMPTY", "Test Customer")
        payment = Mock(spec=PaymentMethod)
        self.assertFalse(self.checkout(payment, empty_order))
        payment.pay.assert_not_called()

    def test_duplicate_checkout_does_not_charge_again(self):
        payment = Mock(spec=PaymentMethod)
        payment.pay.return_value = True
        self.assertTrue(self.checkout(payment))
        self.assertFalse(self.checkout(payment))
        payment.pay.assert_called_once_with(3500)

    def test_invalid_prices_cash_and_quantities_are_rejected(self):
        for build in [
            lambda: DigitalProduct("Bad", -1),
            lambda: PhysicalProduct("Bad", 100, -1),
            lambda: CashPayment(-1),
        ]:
            with self.assertRaises(ValueError):
                build()
        for quantity in [0, -1, 1.5, True]:
            with self.assertRaises(ValueError):
                self.order.add_product(self.ebook, quantity)

    def test_paid_order_rejects_new_items(self):
        self.checkout(CardPayment("4242"))
        with self.assertRaises(ValueError):
            self.order.add_product(self.ebook)

    def test_orders_own_distinct_items_but_can_share_products(self):
        other_order = Order("TEST-3", "Another Customer")
        other_order.add_product(self.keyboard)
        self.assertIsNot(self.order.items[0], other_order.items[0])
        self.assertIs(self.order.items[0].product,
                      other_order.items[0].product)


if __name__ == "__main__":
    unittest.main()
