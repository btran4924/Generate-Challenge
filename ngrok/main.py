import http.client
import json
import dotenv
import os

dotenv.load_dotenv()
id = os.getenv('ID')

conn = http.client.HTTPSConnection("challenge.generatenu.com")

payloadJson = {
  "url": "https://8ad1bd50b1dd.ngrok-free.app"
}

payload = json.dumps(payloadJson)

headers = { 'Content-Type': "application/json" }

conn.request("POST", f"/api/v1/challenge/backend/{id}/ngrok/submit", payload, headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))