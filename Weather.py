
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
import requests
from datetime import datetime

ctk.set_appearance_mode("dark")

BG = "#111225"
WHITE = "#FFFFFF"


class JayWeather:

    def __init__(self, root):
        self.root = root
        self.root.title("Jay Weather.in | Pro Edition")
        self.root.geometry("1100x850")
        self.root.minsize(900, 700)
        self.root.configure(fg_color=BG)

        self.canvas = tk.Canvas(
            root, highlightthickness=0, bd=0, bg=BG
        )
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.canvas.tk.call("lower", self.canvas._w)

        self.particles = []
        self.draw_gradient()
        self.create_ui()
        self.animate()

        self.root.bind("<Configure>", self.resize_background)
        self.get_weather("Surat")

    # BACKGROUND
    def draw_gradient(self):
        self.canvas.delete("gradient")
        width = max(self.root.winfo_width(), 1)
        height = max(self.root.winfo_height(), 1)

        colors = [
            (13, 15, 34),
            (37, 25, 65),
            (75, 35, 83),
            (113, 48, 83)
        ]

        for y in range(100):
            p = y / 99
            segment = p * (len(colors) - 1)
            i = min(int(segment), len(colors) - 2)
            f = segment - i

            rgb = tuple(
                int(colors[i][j] + (colors[i+1][j] - colors[i][j]) * f)
                for j in range(3)
            )
            color = "#%02x%02x%02x" % rgb

            y1 = int(height * y / 100)
            y2 = int(height * (y + 1) / 100)

            self.canvas.create_rectangle(
                0, y1, width, y2 + 1,
                fill=color, outline=color, tags="gradient"
            )

        self.canvas.tag_lower("gradient")

    def resize_background(self, event=None):
        if event and event.widget != self.root:
            return
        self.draw_gradient()

    # ANIMATED WEATHER PARTICLES
    def set_animation(self, code):
        for item in self.particles:
            self.canvas.delete(item[0])
        self.particles.clear()

        width = max(self.root.winfo_width(), 900)
        height = max(self.root.winfo_height(), 700)

        if code in (61, 63, 65, 80, 81, 82, 95, 96, 99):
            for i in range(28):
                x = (i * 79) % width
                y = (i * 43) % height
                item = self.canvas.create_line(
                    x, y, x - 4, y + 18,
                    fill="#62C9FF", width=2,
                    tags="particle"
                )
                self.particles.append((item, 5, "rain"))

        elif code == 0:
            for i in range(18):
                x = (i * 97) % width
                y = (i * 53) % height
                item = self.canvas.create_oval(
                    x, y, x + 5, y + 5,
                    fill="#FFC66D", outline="",
                    tags="particle"
                )
                self.particles.append((item, 1, "sun"))

        else:
            for i in range(18):
                x = (i * 89) % width
                y = (i * 61) % height
                item = self.canvas.create_oval(
                    x, y, x + 5, y + 5,
                    fill="#BCA8EF", outline="",
                    tags="particle"
                )
                self.particles.append((item, 1, "cloud"))

        self.canvas.tag_lower("particle")

    def animate(self):
        height = max(self.root.winfo_height(), 700)
        width = max(self.root.winfo_width(), 900)

        for item, speed, kind in self.particles:
            self.canvas.move(item, 0, speed)

            x1, y1, x2, y2 = self.canvas.coords(item)

            if y1 > height:
                x = (x1 + 113) % width
                self.canvas.coords(item, x, -20, x2 - x1 + x, -20 + y2 - y1)

        self.root.after(70, self.animate)

    # UI
    def create_ui(self):
        self.main = ctk.CTkScrollableFrame(
            self.root,
            fg_color="transparent",
            scrollbar_button_color="#7863A7"
        )
        self.main.pack(
            fill="both", expand=True,
            padx=38, pady=22
        )

        # HEADER
        header = ctk.CTkFrame(
            self.main, fg_color="transparent"
        )
        header.pack(fill="x", pady=(0, 18))

        ctk.CTkLabel(
            header,
            text="Jay Weather.in",
            font=("Arial", 29, "bold"),
            text_color=WHITE
        ).pack(side="left")

        ctk.CTkLabel(
            header,
            text="PRO WEATHER DASHBOARD",
            font=("Arial", 10, "bold"),
            text_color="#C6A9FF"
        ).pack(side="left", padx=16, pady=(12, 0))

        ctk.CTkLabel(
            header,
            text="● LIVE",
            font=("Arial", 11, "bold"),
            text_color="#6BE6C0"
        ).pack(side="right", pady=12)

        # SEARCH
        search = ctk.CTkFrame(
            self.main,
            fg_color="#22213B",
            corner_radius=18,
            border_width=1,
            border_color="#49416B"
        )
        search.pack(fill="x", pady=(0, 18))

        self.city_entry = ctk.CTkEntry(
            search,
            placeholder_text="Search city...",
            height=45,
            font=("Arial", 14),
            fg_color="transparent",
            border_width=0,
            text_color=WHITE
        )
        self.city_entry.pack(
            side="left", fill="x", expand=True,
            padx=18, pady=7
        )
        self.city_entry.bind(
            "<Return>", lambda event: self.search()
        )

        ctk.CTkButton(
            search,
            text="SEARCH",
            width=120,
            height=40,
            corner_radius=12,
            fg_color="#8A59D1",
            hover_color="#A16BEA",
            command=self.search
        ).pack(side="right", padx=9, pady=8)

        # HERO
        self.hero = ctk.CTkFrame(
            self.main,
            fg_color="#282447",
            corner_radius=26,
            border_width=1,
            border_color="#68558C"
        )
        self.hero.pack(fill="x", pady=(0, 18))

        hero_content = ctk.CTkFrame(
            self.hero, fg_color="transparent"
        )
        hero_content.pack(fill="x", padx=28, pady=22)

        left = ctk.CTkFrame(
            hero_content, fg_color="transparent"
        )
        left.pack(side="left", fill="both", expand=True)

        ctk.CTkLabel(
            left,
            text="CURRENT WEATHER",
            font=("Arial", 10, "bold"),
            text_color="#B9A9DF"
        ).pack(anchor="w")

        self.city_label = ctk.CTkLabel(
            left, text="SURAT",
            font=("Arial", 25, "bold"),
            text_color=WHITE
        )
        self.city_label.pack(anchor="w", pady=(8, 0))

        self.condition_label = ctk.CTkLabel(
            left, text="Loading...",
            font=("Arial", 15),
            text_color="#E5D8FF"
        )
        self.condition_label.pack(anchor="w", pady=(5, 0))

        self.feels_label = ctk.CTkLabel(
            left, text="Feels like --°",
            font=("Arial", 13),
            text_color="#C6BCE0"
        )
        self.feels_label.pack(anchor="w", pady=(10, 0))

        right = ctk.CTkFrame(
            hero_content, fg_color="transparent"
        )
        right.pack(side="right", padx=10)

        self.temp_label = ctk.CTkLabel(
            right, text="--°",
            font=("Arial", 76, "bold"),
            text_color=WHITE
        )
        self.temp_label.pack(anchor="e")

        ctk.CTkLabel(
            right, text="TEMPERATURE",
            font=("Arial", 10, "bold"),
            text_color="#C6BCE0"
        ).pack(anchor="e")

        # WEATHER DETAIL CARDS
        ctk.CTkLabel(
            self.main, text="WEATHER DETAILS",
            font=("Arial", 13, "bold"),
            text_color="#E4D9FF"
        ).pack(anchor="w", pady=(8, 10))

        cards = ctk.CTkFrame(
            self.main, fg_color="transparent"
        )
        cards.pack(fill="x", pady=(0, 18))

        self.humidity_value = self.make_card(
            cards, "HUMIDITY", "--%",
            "#234C72", "#55C7F5"
        )
        self.wind_value = self.make_card(
            cards, "WIND SPEED", "-- km/h",
            "#493568", "#C19AFF"
        )
        self.rain_value = self.make_card(
            cards, "RAIN CHANCE", "--%",
            "#4C315F", "#F19BCB"
        )

        # SUNRISE AND SUNSET
        ctk.CTkLabel(
            self.main, text="SUNRISE & SUNSET",
            font=("Arial", 13, "bold"),
            text_color="#E4D9FF"
        ).pack(anchor="w", pady=(4, 10))

        sun_frame = ctk.CTkFrame(
            self.main, fg_color="transparent"
        )
        sun_frame.pack(fill="x", pady=(0, 18))

        self.sunrise_value = self.make_card(
            sun_frame, "SUNRISE", "--:--",
            "#70452F", "#FFC66D"
        )
        self.sunset_value = self.make_card(
            sun_frame, "SUNSET", "--:--",
            "#65385B", "#F19BCB"
        )

        # 24 HOUR FORECAST
        ctk.CTkLabel(
            self.main, text="NEXT 24 HOURS",
            font=("Arial", 13, "bold"),
            text_color="#E4D9FF"
        ).pack(anchor="w", pady=(5, 10))

        self.hourly_frame = ctk.CTkScrollableFrame(
            self.main,
            orientation="horizontal",
            height=125,
            fg_color="#211F38",
            corner_radius=18
        )
        self.hourly_frame.pack(fill="x", pady=(0, 18))

        # 7 DAY FORECAST
        ctk.CTkLabel(
            self.main, text="7-DAY FORECAST",
            font=("Arial", 13, "bold"),
            text_color="#E4D9FF"
        ).pack(anchor="w", pady=(4, 10))

        self.daily_frame = ctk.CTkFrame(
            self.main,
            fg_color="#211F38",
            corner_radius=18
        )
        self.daily_frame.pack(fill="x", pady=(0, 15))

        self.status = ctk.CTkLabel(
            self.main,
            text="Powered by Open-Meteo",
            font=("Arial", 11),
            text_color="#A9A0C5"
        )
        self.status.pack(pady=12)

    def make_card(self, parent, title, value, bg, accent):
        card = ctk.CTkFrame(
            parent,
            fg_color=bg,
            corner_radius=18,
            border_width=1,
            border_color=accent,
            height=112
        )
        card.pack(
            side="left", fill="both", expand=True,
            padx=6
        )
        card.pack_propagate(False)

        ctk.CTkLabel(
            card, text=title,
            font=("Arial", 10, "bold"),
            text_color="#E0D9EF"
        ).pack(anchor="w", padx=15, pady=(17, 4))

        value_label = ctk.CTkLabel(
            card, text=value,
            font=("Arial", 23, "bold"),
            text_color=WHITE
        )
        value_label.pack(anchor="w", padx=15)

        return value_label

    # CITY SEARCH
    def search(self):
        city = self.city_entry.get().strip()
        if city:
            self.get_weather(city)

    # WEATHER API
    def get_weather(self, city):
        self.status.configure(text="Loading live weather...")

        try:
            geo = requests.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={
                    "name": city,
                    "count": 1,
                    "language": "en"
                },
                timeout=15
            )
            geo.raise_for_status()

            places = geo.json().get("results", [])

            if not places:
                self.status.configure(text="City not found.")
                messagebox.showerror(
                    "City Not Found",
                    "Please enter a valid city name."
                )
                return

            place = places[0]

            response = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": place["latitude"],
                    "longitude": place["longitude"],
                    "current": (
                        "temperature_2m,"
                        "relative_humidity_2m,"
                        "apparent_temperature,"
                        "wind_speed_10m,"
                        "weather_code"
                    ),
                    "hourly": (
                        "temperature_2m,"
                        "precipitation_probability"
                    ),
                    "daily": (
                        "weather_code,"
                        "temperature_2m_max,"
                        "temperature_2m_min,"
                        "sunrise,"
                        "sunset"
                    ),
                    "forecast_days": 7,
                    "timezone": "auto"
                },
                timeout=15
            )
            response.raise_for_status()

            data = response.json()
            current = data["current"]
            hourly = data["hourly"]
            daily = data["daily"]

            temp = round(current["temperature_2m"])
            feels = round(current["apparent_temperature"])
            humidity = current["relative_humidity_2m"]
            wind = round(current["wind_speed_10m"])
            code = current["weather_code"]

            condition, symbol, color = self.get_condition(code)

            self.city_label.configure(text=place["name"].upper())
            self.condition_label.configure(
                text=f"{symbol}  {condition}"
            )
            self.temp_label.configure(text=f"{temp}°")
            self.feels_label.configure(text=f"Feels like {feels}°")

            self.humidity_value.configure(text=f"{humidity}%")
            self.wind_value.configure(text=f"{wind} km/h")

            # Find current hour
            now = datetime.fromisoformat(current["time"])
            times = hourly["time"]

            start = min(
                range(len(times)),
                key=lambda i: abs(
                    datetime.fromisoformat(times[i]) - now
                )
            )

            rain = hourly["precipitation_probability"][start]
            self.rain_value.configure(
                text=f"{rain if rain is not None else 0}%"
            )

            # Sunrise and sunset
            sunrise = datetime.fromisoformat(
                daily["sunrise"][0]
            ).strftime("%I:%M %p")

            sunset = datetime.fromisoformat(
                daily["sunset"][0]
            ).strftime("%I:%M %p")

            self.sunrise_value.configure(text=sunrise)
            self.sunset_value.configure(text=sunset)

            self.hero.configure(fg_color=color)

            self.show_hourly(hourly, start)
            self.show_daily(daily)
            self.set_animation(code)

            self.status.configure(
                text=f"Last updated: {current['time']}  |  Open-Meteo"
            )

        except requests.RequestException:
            self.status.configure(text="Connection problem.")
            messagebox.showerror(
                "Network Error",
                "Check your internet connection and try again."
            )

        except (KeyError, ValueError, TypeError, IndexError):
            self.status.configure(text="Weather data unavailable.")
            messagebox.showerror(
                "Data Error",
                "Could not process weather information."
            )

    # HOURLY FORECAST
    def show_hourly(self, hourly, start):
        for widget in self.hourly_frame.winfo_children():
            widget.destroy()

        for i in range(start, min(start + 24, len(hourly["time"]))):
            time = datetime.fromisoformat(
                hourly["time"][i]
            ).strftime("%I %p")

            temperature = round(
                hourly["temperature_2m"][i]
            )

            rain = hourly["precipitation_probability"][i]
            rain = rain if rain is not None else 0

            card = ctk.CTkFrame(
                self.hourly_frame,
                fg_color="#343052",
                corner_radius=13,
                width=100,
                height=94
            )
            card.pack(side="left", padx=5, pady=7)
            card.pack_propagate(False)

            ctk.CTkLabel(
                card, text=time,
                font=("Arial", 10, "bold"),
                text_color="#C8BDE9"
            ).pack(pady=(8, 2))

            ctk.CTkLabel(
                card, text=f"{temperature}°",
                font=("Arial", 19, "bold"),
                text_color=WHITE
            ).pack()

            ctk.CTkLabel(
                card, text=f"Rain {rain}%",
                font=("Arial", 9),
                text_color="#76D5F5"
            ).pack()

    # 7 DAY FORECAST
    def show_daily(self, daily):
        for widget in self.daily_frame.winfo_children():
            widget.destroy()

        for i in range(len(daily["time"])):
            date = datetime.fromisoformat(
                daily["time"][i]
            ).strftime("%a, %d %b")

            code = daily["weather_code"][i]
            condition, symbol, _ = self.get_condition(code)

            high = round(daily["temperature_2m_max"][i])
            low = round(daily["temperature_2m_min"][i])

            row = ctk.CTkFrame(
                self.daily_frame,
                fg_color="transparent"
            )
            row.pack(fill="x", padx=15, pady=5)

            ctk.CTkLabel(
                row, text=date,
                width=115, anchor="w",
                font=("Arial", 12, "bold"),
                text_color=WHITE
            ).pack(side="left")

            ctk.CTkLabel(
                row, text=condition,
                width=180, anchor="w",
                font=("Arial", 11),
                text_color="#C7B9E8"
            ).pack(side="left")

            ctk.CTkLabel(
                row, text=f"{high}° / {low}°",
                font=("Arial", 13, "bold"),
                text_color="#FFD08A"
            ).pack(side="right")

    # WEATHER CONDITIONS
    def get_condition(self, code):
        if code == 0:
            return "Clear Sky", "SUN", "#70452F"
        elif code in (1, 2):
            return "Partly Cloudy", "SUN + CLOUD", "#51406C"
        elif code == 3:
            return "Overcast", "CLOUDY", "#394763"
        elif code in (45, 48):
            return "Foggy", "FOGGY", "#46546C"
        elif code in (51, 53, 55, 56, 57):
            return "Drizzle", "DRIZZLE", "#315575"
        elif code in (61, 63, 65, 66, 67, 80, 81, 82):
            return "Rainy", "RAIN", "#254A72"
        elif code in (71, 73, 75, 77, 85, 86):
            return "Snowy", "SNOW", "#466783"
        elif code in (95, 96, 99):
            return "Thunderstorm", "STORM", "#343B65"

        return "Cloudy", "CLOUD", "#46546C"


if __name__ == "__main__":
    root = ctk.CTk()
    app = JayWeather(root)
    root.mainloop()
