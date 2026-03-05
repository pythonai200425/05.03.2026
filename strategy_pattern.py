

from abc import ABC, abstractmethod

# 1. The Strategy Interface
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

# 2. Concrete Strategy A: Credit Card
class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid ${amount} using Credit Card")

# 3. Concrete Strategy B: PayPal
class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid ${amount} using PayPal")

# 4. The Context: Shopping Cart
class ShoppingCart:
    def __init__(self, payment_strategy: PaymentStrategy):
        self.__payment_strategy = payment_strategy

    def checkout(self, amount):
        # The cart doesn't care HOW it pays, just that it can.
        self.__payment_strategy.pay(amount)


# Paying with Credit Card
cart1 = ShoppingCart(CreditCardPayment())
cart1.checkout(100)

# Swapping to PayPal at runtime
cart2 = ShoppingCart(PayPalPayment())
cart2.checkout(250)

# cart2 = ShoppingCart(CryptoPayment())
# cart2.checkout(250)