import requests

def shorten_url(url):
    api_url = f"http://tinyurl.com/api-create.php?url={url}"
    response = requests.get(api_url)
    if response.status_code == 200:
        return response.text
    else:
        return "Error shortening URL"

# example
original_url = "https://www.example.com/long-url-example"
short_url = shorten_url(original_url)
print("Shortened URL:", short_url)
