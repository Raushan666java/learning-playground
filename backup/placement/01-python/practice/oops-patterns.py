"""OOPs & Design Patterns — runnable practice.
Run:  python oops-patterns.py"""

from abc import ABC, abstractmethod


# ==================================================== Pillar: Encapsulation
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance                      # name-mangled private

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("insufficient funds")
        self.__balance -= amount

    @property
    def balance(self):
        return self.__balance


# ==================================================== Pillar: Abstraction
class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, amount: float) -> str: ...


class Razorpay(PaymentGateway):
    def charge(self, amount):
        return f"charged {amount} via razorpay"


class Stripe(PaymentGateway):
    def charge(self, amount):
        return f"charged {amount} via stripe"


# ==================================================== Pillar: Inheritance
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        return f"{self.brand} started"


class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand)                       # ALWAYS call super
        self.doors = doors


class Bike(Vehicle):
    def start(self):                                   # override
        return "kick-started"


# ================================================= Pillar: Polymorphism
def drive(vehicle: Vehicle):
    return vehicle.start()


class Duck:
    def start(self):                                   # duck typing, no inheritance
        return "quack quack"


# ============================================================ MRO & super
class A:
    def who(self):
        return "A"


class B(A):
    def who(self):
        return "B"


class C(A):
    def who(self):
        return "C"


class D(B, C):
    pass


class LoggingMixin:
    def log(self, msg):
        return f"[{self.__class__.__name__}] {msg}"


class Service:
    def run(self):
        return "service ran"


class LoggedService(Service, LoggingMixin):
    pass


# ================================================================ Singleton
class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


# ========================================================== Factory Method
class EmailSender:
    def send(self, msg):
        return f"email: {msg}"


class SmsSender:
    def send(self, msg):
        return f"sms: {msg}"


class NotificationFactory:
    @staticmethod
    def create(kind):
        if kind == "email":
            return EmailSender()
        if kind == "sms":
            return SmsSender()
        raise ValueError(f"unknown channel {kind}")


# ================================================================= Observer
class NewsAgency:
    def __init__(self):
        self.subscribers = []

    def subscribe(self, fn):
        self.subscribers.append(fn)

    def publish(self, news):
        return [fn(news) for fn in self.subscribers]


def email_alert(news):
    return f"EMAIL: {news}"


def sms_alert(news):
    return f"SMS: {news}"


# ================================================================= Strategy
class DiscountStrategy:
    def apply(self, price):
        return price


class FestiveDiscount(DiscountStrategy):
    def apply(self, price):
        return price * 0.8


class VIPDiscount(DiscountStrategy):
    def apply(self, price):
        return price * 0.6


def checkout(price, strategy: DiscountStrategy):
    return strategy.apply(price)


# ================================================================= Adapter
class LegacyPayment:
    def pay_inr(self, amount):
        return f"paid {amount} INR (legacy)"


class PaymentAdapter:
    def __init__(self, legacy):
        self.legacy = legacy

    def charge(self, amount):
        return self.legacy.pay_inr(amount)


# ================================================== Decorator (structural)
class Coffee:
    def cost(self):
        return 5.0


class MilkDecorator:
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 1.5


class SugarDecorator:
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 0.5


# ============================================= Dependency Inversion (SOLID D)
class MessageSender(ABC):
    @abstractmethod
    def send(self, msg): ...


class SmtpSender(MessageSender):
    def send(self, msg):
        return f"smtp sent: {msg}"


class SqsSender(MessageSender):
    def send(self, msg):
        return f"sqs sent: {msg}"


class NotificationService:
    def __init__(self, sender: MessageSender):        # injected abstraction
        self.sender = sender

    def notify(self, msg):
        return self.sender.send(msg)


# ================================================================== TESTS
def test_encapsulation():
    acc = BankAccount("Raushan", 1000)
    try:
        acc.__balance                                # AttributeError: mangled
        assert False
    except AttributeError:
        pass
    acc.deposit(500)
    assert acc.balance == 1500
    try:
        acc.deposit(-10)
        assert False
    except ValueError:
        pass
    print("encapsulation OK")


def test_abstraction():
    try:
        PaymentGateway()
        assert False
    except TypeError:                                # abstract cannot instantiate
        pass
    gateways = [Razorpay(), Stripe()]
    assert gateways[0].charge(100) == "charged 100 via razorpay"
    assert gateways[1].charge(100) == "charged 100 via stripe"
    print("abstraction OK")


def test_inheritance_polymorphism():
    car = Car("Toyota", 4)
    assert car.start() == "Toyota started"
    assert car.doors == 4
    assert drive(Bike("Hero")) == "kick-started"
    assert drive(Duck()) == "quack quack"             # duck typing
    print("inheritance & polymorphism OK")


def test_mro():
    assert D.mro() == [D, B, C, A, object]
    svc = LoggedService()
    assert svc.run() == "service ran"
    assert svc.log("hi") == "[LoggedService] hi"      # mixin works
    print("MRO & mixins OK")


def test_singleton():
    assert Config() is Config()
    print("singleton OK")


def test_factory():
    s = NotificationFactory.create("email")
    assert s.send("hi") == "email: hi"
    try:
        NotificationFactory.create("push")
        assert False
    except ValueError:
        pass
    print("factory OK")


def test_observer():
    agency = NewsAgency()
    agency.subscribe(email_alert)
    agency.subscribe(sms_alert)
    assert agency.publish("BREAKING") == ["EMAIL: BREAKING", "SMS: BREAKING"]
    print("observer OK")


def test_strategy():
    assert checkout(100, FestiveDiscount()) == 80.0
    assert checkout(100, VIPDiscount()) == 60.0
    assert checkout(100, DiscountStrategy()) == 100.0
    print("strategy OK")


def test_adapter():
    adapter = PaymentAdapter(LegacyPayment())
    assert adapter.charge(250) == "paid 250 INR (legacy)"
    print("adapter OK")


def test_decorator_pattern():
    order = SugarDecorator(MilkDecorator(Coffee()))
    assert order.cost() == 7.0                         # 5 + 1.5 + 0.5
    print("decorator (structural) OK")


def test_dependency_inversion():
    service = NotificationService(SmtpSender())
    assert service.notify("x") == "smtp sent: x"
    service2 = NotificationService(SqsSender())        # swap without edits
    assert service2.notify("x") == "sqs sent: x"
    print("dependency inversion OK")


if __name__ == "__main__":
    test_encapsulation()
    test_abstraction()
    test_inheritance_polymorphism()
    test_mro()
    test_singleton()
    test_factory()
    test_observer()
    test_strategy()
    test_adapter()
    test_decorator_pattern()
    test_dependency_inversion()
    print("\nALL TESTS PASSED")
