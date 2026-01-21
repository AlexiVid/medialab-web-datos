import requests
import pandas as pd

url = "https://ghoapi.azureedge.net/api/WHOSIS_000001"

print("Descargando datos de la WHO...")

response = requests.get(url)
data = response.json()

registros = data["value"]

df = pd.DataFrame(registros)

df.to_csv("data/raw.csv", index=False, encoding="utf-8")

print("Archivo data/raw.csv creado.")

