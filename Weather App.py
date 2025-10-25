import requests
import geocoder
from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
from io import BytesIO

API_KEY = "3c6aa275681b3b25316edbe73887104a"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
ICON_URL = "https://openweathermap.org/img/wn/{}@2x.png"

def get_location(city):
    if city:
        return city
    g = geocoder.ip("me")
    return g.city if g.ok else None

def get_weather(city, units="metric"):
    params = {"q": city, "appid": API_KEY, "units": units}
    r = requests.get(BASE_URL, params=params)
    if r.status_code != 200:
        return None
    return r.json()

def get_weather_icon(icon_url):
    r = requests.get(ICON_URL.format(icon_url))
    img = Image.open(BytesIO(r.content))
    return ImageTk.PhotoImage(img)

class WeatherApp(Frame):
    def __init__(self, root):
        self.root = root
        self.root.title("🌤 Advanced Weather App")
        self.root.geometry("430x550")
        self.root.config(bg="#F5F5DC")  # Soft beige background
        self.units = "metric"

        Label(root, text="Weather App", font=("Helvetica", 22, "bold"), bg="#F5F5DC", fg="#3E2723").pack(pady=10)
        self.city_entry = Entry(root, font=("Arial", 14), justify="center", bd=2, relief="solid", fg="#3E2723")
        self.city_entry.pack(pady=10, ipady=5)
        self.city_entry.insert(0, "Enter City Name")

        Button(root, text="Get Weather", font=("Arial", 12, "bold"), bg="#8B4513", fg="white",
               relief="flat", padx=10, pady=5, command=self.fetch_weather).pack(pady=5)

        Button(root, text="Use My Location", font=("Arial", 12, "bold"), bg="#A0522D", fg="white",
               relief="flat", padx=10, pady=5, command=self.use_auto_location).pack(pady=5)

        self.icon_label = Label(root, bg="#F5F5DC")
        self.icon_label.pack(pady=15)

        self.info_label = Label(root, text="", font=("Arial", 14), bg="#F5F5DC", fg="#4B0082", justify="center")
        self.info_label.pack(pady=10)

        self.footer = Label(root, text="☁️ Stay Weather-Aware ☀️", font=("Arial", 11, "italic"),
                            bg="#F5F5DC", fg="#6A0DAD")
        self.footer.pack(side=BOTTOM, pady=5)

    def fetch_weather(self, auto_city=None):
        city = auto_city or self.city_entry.get().strip()
        city = get_location(city)
        if not city:
            messagebox.showerror("Error", "Please enter a city name")
            return

        data = get_weather(city, self.units)
        if not data:
            messagebox.showerror("Error", "Weather not available for this location")
            return

        icon = get_weather_icon(data["weather"][0]["icon"])
        self.icon_label.config(image=icon)
        self.icon_label.image = icon

        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        wind = data["wind"]["speed"]
        humidity = data["main"]["humidity"]

        emojis = {
            "clear sky": "☀️",
            "few clouds": "🌤",
            "scattered clouds": "☁️",
            "broken clouds": "🌥",
            "shower rain": "🌦",
            "rain": "🌧",
            "thunderstorm": "⛈",
            "snow": "❄️",
            "mist": "🌫",
        }

        emoji = emojis.get(desc.lower(), "🌍")

        self.info_label.config(
            text=f"{emoji}\n{city}\n🌡 {temp}°C\n{desc.title()}\n💨 Wind: {wind} m/s\n💧 Humidity: {humidity}%"
        )

    def use_auto_location(self):
        self.fetch_weather(auto_city=None)

if __name__ == "__main__":
    root = Tk()
    app = WeatherApp(root)
    root.mainloop()
