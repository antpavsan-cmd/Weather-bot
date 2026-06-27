import requests as r
def get_prognoz():
	url = (
	"https://api.open-meteo.com/v1/forecast?latitude=58.0105&longitude=56.2502&current=relative_humidity_2m,temperature_2m,apparent_temperature,is_day,cloud_cover,wind_speed_10m,weather_code,visibility&timezone=auto"
)
	try:
		response = r.get(url)
		response.raise_for_status()
		return response.json()["current"]
	except Exception as e:
		return None
if __name__ == "__main__":
	prognoz=get_prognoz()
	print(prognoz)