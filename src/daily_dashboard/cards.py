from abc import ABC, abstractmethod


class Card(ABC):
    def __init__(self, title):
        self.title = title

    @abstractmethod
    def get_text(self):
        pass

    def show(self):
        print(f"--- {self.title} ---")
        print(self.get_text())


class DollarCard(Card):
    def __init__(self, rate):
        super().__init__("Dollar Rate")
        self.__rate = rate

    def get_text(self):
                return (f"1 USD = {self.__rate:.2f} PKR\n"
                "Rates By Exchange Rate API: https://www.exchangerate-api.com")