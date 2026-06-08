from tkinter import *
import requests

API_KEY = "d81ff46566e84222662222b702d28f4f"

def get_weather():
    city = city_entry.get().strip()

    if city == "":
        result_label.config(text="Please enter a city name")
        return

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            data = response.json()

            temp = data["main"]["temp"]
            condition = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]

            result_label.config(
                text=f"City: {city}\n"
                     f"Temperature: {temp}°C\n"
                     f"Condition: {condition}\n"
                     f"Humidity: {humidity}%"
            )
        else:
            data = response.json()
            result_label.config(
                text=f"Error: {data.get('message', 'City not found')}"
            )

    except Exception as e:
        result_label.config(text=f"Error:\n{e}")

# Main Window
root = Tk()
root.title("Weather App")
root.geometry("400x300")

Label(
    root,
    text="Enter City Name",
    font=("Arial", 14)
).pack(pady=10)

city_entry = Entry(
    root,
    font=("Arial", 14),
    width=20
)
city_entry.pack(pady=10)

Button(
    root,
    text="Get Weather",
    command=get_weather,
    font=("Arial", 12)
).pack(pady=10)

result_label = Label(
    root,
    text="",
    font=("Arial", 12),
    justify="left"
)
result_label.pack(pady=20)

root.mainloop()