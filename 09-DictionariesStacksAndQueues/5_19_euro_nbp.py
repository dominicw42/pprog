import json
import urllib.request

url = "https://api.nbp.pl/api/exchangerates/rates/c/eur/last/10/?format=json"
try:
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=10) as response:
        nbp_data = json.loads(response.read().decode('utf-8'))
    with open("euro.json", "w", encoding="utf-8") as f:
        json.dump(nbp_data, f, indent=4)
except Exception as e:
    print(f"Could not fetch live data ({e}), reading existing euro.json if available...")

with open("euro.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(f"{'Date':<16}{'Buying Rate':<16}{'Selling Rate'}")
print("=" * 44)
for rate in data.get("rates", []):
    print(f"{rate['effectiveDate']:<16}{rate['bid']:<16.4f}{rate['ask']:.4f}")
