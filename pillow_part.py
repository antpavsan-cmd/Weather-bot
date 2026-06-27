from PIL import Image
from PIL import ImageDraw, ImageFont
from pathlib import Path
from parser import get_prognoz

BASE_DIR =Path(__file__).resolve().parent
prognoz=get_prognoz()
def get_pictures(prognoz,BASE_DIR):
	precipitation = False
	is_day = False
	picture_path = None
	fon_path= None
	#fones
	if prognoz["is_day"]==1:
		is_day=True
		if prognoz["cloud_cover"]<=10:
			fon_path = Path(BASE_DIR,"images","fones","clear_sky_day.png")
		else:
			fon_path = Path(BASE_DIR,"images","fones","cloud_sky_day.png")
	else:
		if prognoz["cloud_cover"]<=10:
			fon_path = Path(BASE_DIR,"images","fones","clear_sky_night.png")
		else:
			fon_path = Path(BASE_DIR,"images","fones","cloud_sky_night.png")
	#precipitation pictures
	if prognoz["weather_code"] in (51,55,53,61,65,63,80,81,82,66,67,56,57):
		picture_path=Path(BASE_DIR,"images","weather_pictures","rain.png")
		precipitation = True
	elif prognoz["weather_code"] in (71,73,75,77,85,86):
		picture_path=Path(BASE_DIR,"images","weather_pictures","snow.png")
		precipitation = True
	elif prognoz["weather_code"] in (95,96,99):
		picture_path=Path(BASE_DIR,"images","weather_pictures","thunder.png")
		precipitation = True
	#cloud pictures
	if is_day:
		if prognoz["cloud_cover"] < 10 and not precipitation:
			picture_path=Path(BASE_DIR,"images","weather_pictures","clear_day.png")
		elif prognoz["cloud_cover"] >=10 and prognoz["cloud_cover"]<51 and not precipitation:
			picture_path=Path(BASE_DIR,"images","weather_pictures","1_cloud_day.png")
		elif prognoz["cloud_cover"] >=51 and prognoz["cloud_cover"]<90 and not precipitation:
			picture_path=Path(BASE_DIR,"images","weather_pictures","2_cloud_day.png")
	else:
		if prognoz["cloud_cover"] < 10 and not precipitation:
			picture_path=Path(BASE_DIR,"images","weather_pictures","clear_night.png")
		elif prognoz["cloud_cover"] >=10 and prognoz["cloud_cover"]<51 and not precipitation:
			picture_path=Path(BASE_DIR,"images","weather_pictures","1_cloud_night.png")
		elif prognoz["cloud_cover"] >=51 and prognoz["cloud_cover"]<90 and not precipitation:
			picture_path=Path(BASE_DIR,"images","weather_pictures","2_cloud_night.png")
	if prognoz["cloud_cover"] >=90 and prognoz["cloud_cover"]<99 and not precipitation:
		picture_path=Path(BASE_DIR,"images","weather_pictures","cloud_3.png")
	elif prognoz["cloud_cover"] >=99 and not precipitation:
		picture_path=Path(BASE_DIR,"images","weather_pictures","cloud_4.png")
	if picture_path is None or fon_path is None:
		print("error")
	else:
		fon = Image.open(fon_path)
		picture = Image.open(picture_path)
		return fon,picture,is_day
def picture_assembling(BASE_DIR,prognoz):
	font = ImageFont.truetype("RobotoMono.ttf", 24)
	font_big = ImageFont.truetype("RobotoMono.ttf", 80)
	font_small = ImageFont.truetype("RobotoMono.ttf", 16)
	fon,picture,is_day = get_pictures(prognoz,BASE_DIR)
	if is_day:
		colour="black"
	elif not is_day:
		colour="white"
	draw = ImageDraw.Draw(fon)
	fon.paste(picture,box=(5,10),mask=picture)
	humidity_text = f"влажность:{prognoz['relative_humidity_2m']}%"
	cloud_text = f"облачность:{prognoz['cloud_cover']}%"
	wind_text= f"скорость ветра:{prognoz['wind_speed_10m']}м/с"
	visibility_text = f"видимость:{prognoz['visibility']}м"
	draw.text((16,182),humidity_text,fill=colour, font=font)
	draw.text((16,228),cloud_text,fill=colour,font=font)
	draw.text((16,278),wind_text,fill=colour, font=font)
	draw.text((16,321),visibility_text,fill=colour,font=font)
	temperature_text = f"{int(prognoz['temperature_2m'])}°"
	appar_temp_text = f"ощущается как:{int(prognoz['apparent_temperature'])}°"
	draw.text((210,10),temperature_text,fill=colour,font=font_big)
	draw.text((193,118),appar_temp_text,fill=colour,font=font_small)
	fon.save("picture.png")
if __name__=="__main__":
	picture_assembling(BASE_DIR,prognoz)