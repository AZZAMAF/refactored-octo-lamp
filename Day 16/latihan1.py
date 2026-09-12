
import requests

url = 'https://dummyjson.com/products'

def safe_connection(url_api):
     # Menyertakan User-Agent agar tidak diblokir oleh sistem keamanan server
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    try:
        response = requests.get(url_api, headers=headers, timeout=5)
        response.raise_for_status() 
        return response.json()
    except Exception  as e:
        print("eror:",e)

print(safe_connection(url))