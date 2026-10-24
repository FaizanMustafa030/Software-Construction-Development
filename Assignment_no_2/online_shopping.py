
from abc import ABC, abstractmethod


class Product(ABC):
    def __init__(self, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative.")
        self.name = name
        self.price = price

    @abstractmethod
    def get_price(self):
        """Return the final cost of one unit."""
        pass


class PhysicalProduct(Product):
    def __init__(self, name, price, shipping_fee):
        super().__init__(name, price)
        if shipping_fee < 0:
            raise ValueError("Shipping fee cannot be negative.")
        self.shipping_fee = shipping_fee

    def get_price(self):
        # In this assignment, shipping is charged per unit.
        return self.price + self.shipping_fee


class DigitalProduct(Product):
    def get_price(self):
        # A downloadable product has no shipping fee.
        return self.price


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """Return True when payment succeeds; otherwise return False."""
        pass


class CardPayment(PaymentMethod):
    def __init__(self, last_four):
        # Store a demo label only, not a real card number.
        self.last_four = last_four

    def pay(self, amount):
        print(f"Demo card **** {self.last_four}: PKR {amount:.2f}")
        print("Simulated card payment approved.")
        return True


class CashPayment(PaymentMethod):
    def __init__(self, cash_given):
        if cash_given < 0:
            raise ValueError("Cash cannot be negative.")
        self.cash_given = cash_given

    def pay(self, amount):
        if self.cash_given < amount:
            shortfall = amount - self.cash_given
            print(f"Payment failed: PKR {shortfall:.2f} more needed.")
            return False
        print(f"Cash received: PKR {self.cash_given:.2f}")
        print(f"Change returned: PKR {self.cash_given - amount:.2f}")
        return True


class OrderItem:
    def __init__(self, product, quantity):
        if type(quantity) is not int or quantity < 1:
            raise ValueError("Quantity must be a positive integer.")
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        # The product's actual class decides how its price is calculated.
        return self.product.get_price() * self.quantity


class Order:
    def __init__(self, order_id, customer_name):
        self.order_id = order_id
        self.customer_name = customer_name
        self.items = []
        self.paid = False

    def add_product(self, product, quantity=1):
        if self.paid:
            raise ValueError("A paid order cannot be changed.")
        # Each order creates and owns its own line items.
        self.items.append(OrderItem(product, quantity))

    def total(self):
        return sum(item.subtotal() for item in self.items)

    def show_summary(self):
        print(f"Order: {self.order_id} | Customer: {self.customer_name}")
        for item in self.items:
            print(f"{item.quantity} x {item.product.name}: "
                  f"PKR {item.subtotal():.2f}")
        print(f"Total amount: PKR {self.total():.2f}")


class Checkout:
    def __init__(self, order, payment_method):
        self.order = order
        self.payment_method = payment_method

    def process(self):
        if self.order.paid:
            print("Checkout rejected: this order is already paid.")
            return False
        if not self.order.items:
            print("Checkout rejected: the order is empty.")
            return False

        self.order.show_summary()
        amount = self.order.total()
        if self.payment_method.pay(amount):
            self.order.paid = True
            print("Checkout completed. Order status: PAID")
            return True
        print("Checkout not completed. Order status: UNPAID")
        return False


def main():
    keyboard = PhysicalProduct("Keyboard", 2500, 200)
    ebook = DigitalProduct("Python E-book", 800)

    print("ONLINE SHOPPING DEMO - simulated payments only")
    print("\nCASE 1 - CARD PAYMENT")
    card_order = Order("ORD-101", "Faizan Mustafa")
    card_order.add_product(keyboard)
    card_order.add_product(ebook)
    Checkout(card_order, CardPayment("4242")).process()

    # A separate order demonstrates cash without charging one order twice.
    print("\nCASE 2 - CASH PAYMENT")
    cash_order = Order("ORD-102", "Faizan Mustafa")
    cash_order.add_product(keyboard)
    cash_order.add_product(ebook)
    Checkout(cash_order, CashPayment(4000)).process()


if __name__ == "__main__":
    main()
