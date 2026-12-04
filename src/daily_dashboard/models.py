from pydantic import BaseModel, field_validator


class DollarResponse(BaseModel):
    rates: dict[str, float]

    @field_validator("rates")
    @classmethod
    def must_have_pkr(cls, rates):
        if "PKR" not in rates:
            raise ValueError("PKR rate is missing in the API response")
        return rates

    @property
    def pkr(self) -> float:
        return self.rates["PKR"]


class GeoPlace(BaseModel):
    name: str
    latitude: float
    longitude: float


class GeoResponse(BaseModel):
    results: list[GeoPlace] = []


class WeatherCurrent(BaseModel):
    temperature_2m: float


class WeatherResponse(BaseModel):
    current: WeatherCurrent


class AirCurrent(BaseModel):
    us_aqi: int | None = None


class AirResponse(BaseModel):
    current: AirCurrent


class HijriMonth(BaseModel):
    en: str


class HijriDate(BaseModel):
    day: str
    month: HijriMonth
    year: str


class HijriData(BaseModel):
    hijri: HijriDate


class HijriResponse(BaseModel):
    data: HijriData