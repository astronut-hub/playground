import time


class WeatherAPI:
    def fetch(self, city: str) -> str:
        time.sleep(0.2)  # Simulated network call
        return f"{city}: 24°C, clear"


class WeatherProxy:
    def __init__(self, api: WeatherAPI, max_calls: int = 3) -> None:
        self._api = api
        self._cache: dict[str, str] = {}
        self._calls = 0
        self._max_calls = max_calls

    def fetch(self, city: str) -> str:
        if city in self._cache:
            return f"[cached] {self._cache[city]}"

        self._calls += 1
        if self._calls > self._max_calls:
            raise RuntimeError("Rate limit exceeded")

        data = self._api.fetch(city)
        self._cache[city] = data
        return data


proxy = WeatherProxy(WeatherAPI(), max_calls=2)
print(proxy.fetch("Pune"))        # Pune: 24°C, clear
print(proxy.fetch("Pune"))        # [cached] Pune: 24°C, clear
print(proxy.fetch("Delhi"))       # Delhi: 24°C, clear
# proxy.fetch("Mumbai")         # RuntimeError: Rate limit exceeded
