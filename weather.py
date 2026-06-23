import requests

city = input("Enter city name: ")



api_key = "8e08efa0ba4ecce04e57775882f67d20"


url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
response = requests.get(url)

print(response.status_code)
if response.status_code == 200:
    print("Success")
else:
    print("City not found")
data = response.json()

city_name = data["name"]
temperature = data["main"]["temp"]
humidity = data["main"]["humidity"]
description = data["weather"][0]["description"]
wind_speed = data["wind"]["speed"]
feels_like = data["main"]["feels_like"]

print("--------------")
print("Weather Report")
print("--------------")
print("City:", city_name)
print("Temperature:", temperature, "°C")
print("Feels Like:", feels_like, "°C")
print("Humidity:", humidity, "%")
print("Wind Speed:", wind_speed, "m/s")
print("Condition:", description)

