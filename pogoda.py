import tkinter as tk
from tkinter import messagebox
import requests
class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Погода")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#202B3B")

        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="🌤 Погода",
            font=("Arial", 26, "bold"),
            fg="white",
            bg="#202B3B"
        )
        title.pack(pady=20)

        self.city_entry = tk.Entry(
            self.root,
            font=("Arial", 16),
            justify="center"
        )
        self.city_entry.pack(pady=10)
        self.city_entry.insert(0, "Tashkent")

        search_btn = tk.Button(
            self.root,
            text="Найти погоду",
            font=("Arial", 14),
            bg="#4A90E2",
            fg="white",
            command=self.get_weather
        )
        search_btn.pack(pady=10)

        self.city_label = tk.Label(
            self.root,
            text="Город",
            font=("Arial", 20),
            fg="white",
            bg="#202B3B"
        )
        self.city_label.pack(pady=15)

        self.temp_label = tk.Label(
            self.root,
            text="--°C",
            font=("Arial", 45, "bold"),
            fg="white",
            bg="#202B3B"
        )
        self.temp_label.pack(pady=10)

        self.desc_label = tk.Label(
            self.root,
            text="Введите город",
            font=("Arial", 16),
            fg="white",
            bg="#202B3B"
        )
        self.desc_label.pack(pady=10)

        self.humidity_label = tk.Label(
            self.root,
            text="💧 Влажность: --%",
            font=("Arial", 14),
            fg="white",
            bg="#202B3B"
        )
        self.humidity_label.pack(pady=10)

        self.wind_label = tk.Label(
            self.root,
            text="💨 Ветер: -- км/ч",
            font=("Arial", 14),
            fg="white",
            bg="#202B3B"
        )
        self.wind_label.pack(pady=10)

    def get_weather(self):
        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning("Ошибка", "Введите название города")
            return

        try:
            geo_url = "https://geocoding-api.open-meteo.com/v1/search"
            geo_response = requests.get(
                geo_url,
                params={"name": city, "count": 1, "language": "ru"},
                timeout=10
            )
            geo_response.raise_for_status()

            results = geo_response.json().get("results", [])

            if not results:
                messagebox.showerror("Ошибка", "Город не найден")
                return

            place = results[0]

            weather_url = "https://api.open-meteo.com/v1/forecast"

            response = requests.get(
                weather_url,
                params={
                    "latitude": place["latitude"],
                    "longitude": place["longitude"],
                    "current": (
                        "temperature_2m,"
                        "relative_humidity_2m,"
                        "wind_speed_10m,"
                        "weather_code"
                    ),
                    "timezone": "auto"
                },
                timeout=10
            )
            response.raise_for_status()

            weather = response.json()["current"]

            self.city_label.config(text=place["name"])
            self.temp_label.config(
                text=f'{weather["temperature_2m"]}°C'
            )
            self.desc_label.config(
                text=self.get_description(weather["weather_code"])
            )
            self.humidity_label.config(
                text=f'💧 Влажность: {weather["relative_humidity_2m"]}%'
            )
            self.wind_label.config(
                text=f'💨 Ветер: {weather["wind_speed_10m"]} км/ч'
            )

        except requests.RequestException:
            messagebox.showerror(
                "Ошибка",
                "Не удалось подключиться к серверу"
            )
        except (KeyError, ValueError):
            messagebox.showerror(
                "Ошибка",
                "Не удалось обработать данные погоды"
            )

    def get_description(self, code):
        descriptions = {
            0: "☀️ Ясно",
            1: "🌤 Почти ясно",
            2: "⛅ Переменная облачность",
            3: "☁️ Облачно",
            45: "🌫 Туман",
            51: "🌦 Морось",
            61: "🌧 Небольшой дождь",
            63: "🌧 Дождь",
            65: "🌧 Сильный дождь",
            71: "🌨 Снег",
            80: "🌦 Ливень",
            95: "⛈ Гроза"
        }
        return descriptions.get(code, "Погодные условия")


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()