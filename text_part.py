def get_text(prognoz):
	if prognoz["weather_code"] in (51,55,53,61,65,63,80,81,82,66,67,56,57):
		precipitation = "дождь"
	elif prognoz["weather_code"] in (71,73,75,77,85,86):
		precipitation = "снегопад"
	elif prognoz["weather_code"] in (95,96,99):
		precipitation = "гроза"
	else:
		precipitation = "---"
	text = f"прогноз погоды:\n\nТемпература: {prognoz['temperature_2m']}°, ощущается как {prognoz['apparent_temperature']}°\n\nОсадки: {precipitation}\n\nВлажность: {prognoz['relative_humidity_2m']}%\n\nОблачность: {prognoz['cloud_cover']}%\n\nСкорость ветра: {prognoz['wind_speed_10m']}м/с\n\nВидимость: {prognoz['visibility']}м"
	return text
if __name__=="__main__":
	from parser import get_prognoz
	prognoz=get_prognoz()
	text=get_text(prognoz)
	print(text)