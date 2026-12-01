#Задание 1
#1.1. Создать родительский класс Product (Базовый товар):
class Product:
    def __init__ (self, name, price = 0):
        self.name = name
        self.__price = 0
        self.set_price(price)
        
    def set_price (self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print(f'Ошибка безопасности: Цена товара "{self.name}" должна быть положительной!')

    def get_price (self):
        return self.__price

    def calculate_cost (self):
        return self.get_price()

    def get_display_info (self):
        print(f'Товар: {self.name} | Цена: {self.__price} руб.')


#1.2. Создать дочерний класс WeighableProduct (Весовой товар)
class WeighableProduct (Product):
    def __init__ (self, name, price, weight):
        super().__init__(name, price)
        self.weight = weight

    def calculate_cost (self):
        return self.get_price() * self.weight

    def get_display_info (self):
        print(f'Весовой товар: {self.name} | Вес: {self.weight} кг | Итого: {self.calculate_cost()} руб.')
        

#1.3. Создать дочерний класс PackagedProduct (Товар в упаковке):
class PackagedProduct (Product):
    def __init__ (self, name, price, quantity):
        super().__init__(name, price)
        self.quantity = quantity

    def calculate_cost (self):
        return self.get_price() * self.quantity

    def get_display_info (self):
        print(f'Упаковка: {self.name} | Количество: {self.quantity} шт. | Итого: {self.calculate_cost()} руб.')


#1.4 Симуляция работы кассы:
#Входные данные: Молоко: 100 руб., Яблоки: 50 руб./кг, 2.5 кг., Яйца (поштучно в упаковке): 12 руб./шт., 10 шт.

cart = []

milk = Product('Молоко', 100)
apples = WeighableProduct('Яблоки', 50, 2.5)
eggs = PackagedProduct('Яйца', 12, 10)

cart.extend([milk, apples, eggs])

#Проверяем работу сеттера - метода set_price(), при попытке установить отрицательное значение цены товара
milk.set_price(-200)

#Создаем функцию print_receipt для печати чека для корзины товаров и расчета общей стоимости корзины
def print_receipt (cart: list[Product]):
    total_price = 0
    print('--- Чек EcoMarket ---')
    for product in cart:
        product.get_display_info()
        total_price += product.calculate_cost()
    print(f'---------------------\nИТОГО К ОПЛАТЕ: {total_price} руб.')

print_receipt(cart)


