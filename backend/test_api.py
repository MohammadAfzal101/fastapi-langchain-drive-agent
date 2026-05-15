import requests

url = "http://localhost:8000/api/v1/chat"
payload = {"message": "find all the pdf file"}

print("Sending request to backend...")
try:
    response = requests.post(url, json=payload, timeout=30)
    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())
except Exception as e:
    print("Error:", e)
