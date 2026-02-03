import requests

def fetch_sample_api_data():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)

    if response.status_code != 200:
        return []

    return response.json()[:5]
