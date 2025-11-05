import requests

API_KEY = "bataa"  # OpenWeatherMap-с авсан API түлхүүрээ энд тавина уу
city = "Erdenet"           # Хотын нэрийг өөрчилж болно
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)
    response.raise_for_status()  # HTTP алдаа шалгах
    data = response.json()

    temperature = data['main']['temp']
    pressure = data['main']['pressure']
    humidity = data['main']['humidity']
    description = data['weather'][0]['description']

    print(f"{city} хотод {temperature}°C байна.")
    print(f"Даралт: {pressure} hPa")
    print(f"Чийгшил: {humidity}%")
    print("Цаг агаар:", description)

except requests.exceptions.HTTPError as err:
    print("HTTP алдаа гарлаа:", err)
except requests.exceptions.RequestException as e:
    print("Сүлжээний алдаа гарлаа:", e)
except KeyError:
    print("Мэдээлэл уншихад алдаа гарлаа. Хотын нэр буруу байж магадгүй.")