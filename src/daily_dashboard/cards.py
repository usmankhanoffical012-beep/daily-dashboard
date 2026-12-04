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

    def to_dict(self):
        return {"title": self.title, "text": self.get_text()}


class DollarCard(Card):
    def __init__(self, rate):
        super().__init__("Dollar Rate")
        self.__rate = rate

    def get_text(self):
        return (f"1 USD = {self.__rate:.2f} PKR\n"
                "Rates By Exchange Rate API: https://www.exchangerate-api.com")


class WeatherCard(Card):
    def __init__(self, city, temperature, aqi):
        super().__init__(f"Weather in {city}")
        self.__temperature = temperature
        self.__aqi = aqi

    def __aqi_label(self):
        if self.__aqi is None:
            return "not available"
        if self.__aqi <= 50:
            return f"{self.__aqi} (Good)"
        if self.__aqi <= 100:
            return f"{self.__aqi} (Moderate)"
        if self.__aqi <= 150:
            return f"{self.__aqi} (Unhealthy for sensitive groups)"
        if self.__aqi <= 200:
            return f"{self.__aqi} (Unhealthy)"
        if self.__aqi <= 300:
            return f"{self.__aqi} (Very unhealthy)"
        return f"{self.__aqi} (Hazardous)"

    def get_text(self):
        return (f"Temperature: {self.__temperature} C\n"
                f"Air quality (US AQI): {self.__aqi_label()}\n"
                "Data: Open-Meteo.com, air quality by CAMS")


class HijriCard(Card):
    def __init__(self, day, month, year):
        super().__init__("Islamic Date")
        self.__day = day
        self.__month = month
        self.__year = year

    def get_text(self):
        return (f"{self.__day} {self.__month} {self.__year} AH\n"
                "Calendar-based date. It can differ by one day from "
                "Pakistan's moon sighting.")


class ErrorCard(Card):
    def get_text(self):
        return "Could not load this card right now."


def stream_cards(cards):
    for card in cards:
        yield card