import tkinter as tk
import urllib.request
import urllib.parse
import json
import time

API_KEY = "YOUR_API_KEY_HERE"  # replace with a valid OpenWeatherMap API key

def getWeather(event=None):
    city = textfield.get().strip()
    if not city:
        return

    query = urllib.parse.urlencode({
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    })
    url = f"https://api.openweathermap.org/data/2.5/weather?{query}"

    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            json_data = json.load(response)
    except Exception:
        label1.config(text="Network error")
        label2.config(text="")
        return

    if str(json_data.get("cod")) != "200":
        message = json_data.get("message", "City not found")
        label1.config(text="Error")
        label2.config(text=message.capitalize())
        return

    condition = json_data["weather"][0]["main"]
    temp = json_data["main"]["temp"]
    min_temp = json_data["main"]["temp_min"]
    max_temp = json_data["main"]["temp_max"]
    pressure = json_data["main"]["pressure"]
    humidity = json_data["main"]["humidity"]
    wind = json_data["wind"]["speed"]
    sunrise = time.strftime("%I:%M:%S", time.gmtime(json_data["sys"]["sunrise"] - 21600))
    sunset = time.strftime("%I:%M:%S", time.gmtime(json_data["sys"]["sunset"] - 21600))

    final_info = f"{condition}\n{int(temp)}°C"
    final_info1 = (
        f"Min Temp: {int(min_temp)}°C\n"
        f"Max Temp: {int(max_temp)}°C\n"
        f"Pressure: {pressure} hPa\n"
        f"Humidity: {humidity}%\n"
        f"Wind Speed: {wind} m/s\n"
        f"Sunrise: {sunrise}\n"
        f"Sunset: {sunset}"
    )

    label1.config(text=final_info)
    label2.config(text=final_info1)

canvas = tk.Tk()
canvas.geometry("600x500")
canvas.title("Weather App")

f = ("poppins", 15, "bold")
t = ("poppins", 35, "bold")

textfield = tk.Entry(canvas, font=t)
textfield.pack(pady=20)
textfield.focus_set()
textfield.bind("<Return>", getWeather)

label1 = tk.Label(canvas, font=t)
label1.pack()

label2 = tk.Label(canvas, font=f)
label2.pack()

canvas.mainloop() 

