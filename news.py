import requests


api_key = "71b791bddd694511abdd1d2602935039"

def get_news(topic):

    url = f"https://newsapi.org/v2/everything?q={topic}&apiKey={api_key}"

    response = requests.get(url)

    data = response.json()

    return data["articles"]

def show_headlines(articles):
  for index, article in enumerate(articles[:5], start=1):
    title = article["title"]
    author = article.get("author", "Unknown")
    print(index, article["title"], "by", author)
topic = input("Enter topic: ")

articles = get_news(topic)

show_headlines(data["articles"])