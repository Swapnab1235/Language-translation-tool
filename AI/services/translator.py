import requests

def translate_text(text, source, target):
    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    response = requests.get(url, params=params)
    data = response.json()

    return data['responseData']['translatedText']
