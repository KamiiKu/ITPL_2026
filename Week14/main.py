import requests

api_key = "5be5bc3bd1299fca70a7f3692341faa3"

city = "Seoul"
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print(f"Weather in {city}:")
    print(f"Temperature: {data['main']['temp']}°C")
    print(f"Description: {data['weather'][0]['description']}")
else:
    print(f"Error:", response.status_code, response.text)
    print("Could not retrieve weather data.")

url = "https://jsonplaceholder.typicode.com/posts"
payload = {
    "title": "My New Post",
    "body": "This is the content of my new post.",
    "userId": 1
}

response = requests.post(url, json=payload)

if response.status_code == 201:
    print("Creates Succsessfully: ", response.json())
else:
    print("Failed:", response.status_code, response.text)