
import json
from urllib.request import Request, urlopen

url = "http://127.0.0.1:8000/graphql"

query = """
query {
    semuaServer {
        id
        jumlahCore
        kodeRak
        namaServer
        aktif
        penggunaanCpu
    }
}
"""

payload = json.dumps({"query": query}).encode("utf-8")

request = Request(
    url,
    data=payload,
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urlopen(request) as response:
    hasil = json.loads(response.read().decode("utf-8"))

print("DATA SERVER DARI GRAPHQL:")
print(json.dumps(hasil, indent=4))
