import urllib.parse
import requests


def fix_weather_text(desc: str, temp_c: float) -> str:
    """Fixes winter precipitation descriptions (e.g., rain/drizzle in freezing temps)."""
    low = desc.lower()
    if temp_c <= -2 and ("rain" in low or "drizzle" in low):
        if "heavy" in low or "shower" in low:
            return "Overcast, snow"
        return "Overcast, light snow possible"
    return desc

def get_weather_vars(city_name: str):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    encoded_city = urllib.parse.quote(city_name)
    url = f"http://wttr.in/{encoded_city}"

    try:
        response = requests.get(
            url,
            params={"format": "j1", "lang": "en"},
            headers=headers,
            timeout=20,  # Даем серверу 20 секунд вместо 10
        )
        if response.status_code != 200 or not response.text.strip():
            return None
    except requests.exceptions.RequestException as e:
        print(f"Ошибка соединения с wttr.in: {e}")
        return None

    data = response.json()
    curr = data["current_condition"][0]
    tomorrow = data["weather"][1]

    # Pressure calculation adjusted for city elevation above sea level
    area_info = data.get("nearest_area", [{}])[0]
    elevation_m = float(area_info.get("elevation", 310) or 310)
    sea_level_mmhg = float(curr["pressure"]) * 0.750062
    real_pressure_mmhg = round(sea_level_mmhg - (elevation_m / 10.5))

    # Current wind and temperature calculation
    wind_ms = round(float(curr["windspeedKmph"]) / 3.6, 1)
    temp_c = float(curr["temp_C"])
    raw_desc = curr["weatherDesc"][0]["value"]

    # Warnings collection
    warnings_list = []
    if wind_ms >= 15:
        warnings_list.append(f"Strong wind: {wind_ms} m/s")
    if temp_c <= -25:
        warnings_list.append(f"Extreme cold: {temp_c}°C")
    if temp_c >= 30:
        warnings_list.append(f"Extreme heat: {temp_c}°C")
    if "freezing" in raw_desc.lower() or (-3 <= temp_c <= 1 and float(curr["humidity"]) >= 85):
        warnings_list.append("Black ice possible")
    if real_pressure_mmhg >= 760:
        warnings_list.append(f"High pressure ({real_pressure_mmhg} mmHg)")
    elif real_pressure_mmhg <= 730:
        warnings_list.append(f"Low pressure ({real_pressure_mmhg} mmHg)")

    # Tomorrow's forecast calculation (daytime slice 12:00)
    tom_noon = tomorrow["hourly"][4]
    tom_temp_max = float(tomorrow["maxtempC"])
    tom_raw_desc = tom_noon["weatherDesc"][0]["value"]
    tom_wind_ms = round(float(tom_noon["windspeedKmph"]) / 3.6, 1)

    # ==========================================
    # READY VARIABLES FOR FLET UI
    # ==========================================
    city = city_name

    # Now
    now_weather = fix_weather_text(raw_desc, temp_c)
    now_temp = f"{curr['temp_C']} °C"
    now_feels_like = f"{curr['FeelsLikeC']} °C"
    now_humidity = f"{curr['humidity']} %"
    now_pressure = f"{real_pressure_mmhg} mmHg"
    now_wind_speed = f"{wind_ms} m/s"
    now_wind_angle = f"{curr['winddirDegree']}° ({curr['winddir16Point']})"

    # Warnings (single string separated by commas)
    warnings = ", ".join(warnings_list) if warnings_list else "No warnings"

    # Tomorrow
    tom_date = tomorrow["date"]
    tom_weather = fix_weather_text(tom_raw_desc, tom_temp_max)
    tom_temp_min = f"{tomorrow['mintempC']} °C"
    tom_temp_max_str = f"{tomorrow['maxtempC']} °C"
    tom_feels_like = f"{tom_noon['FeelsLikeC']} °C"
    tom_wind_speed = f"{tom_wind_ms} m/s"
    tom_wind_angle = f"{tom_noon['winddirDegree']}° ({tom_noon['winddir16Point']})"

    return (
        city,
        now_weather,
        now_temp,
        now_feels_like,
        now_humidity,
        now_pressure,
        now_wind_speed,
        now_wind_angle,
        warnings,
        tom_date,
        tom_weather,
        tom_temp_min,
        tom_temp_max_str,
        tom_feels_like,
        tom_wind_speed,
        tom_wind_angle,
    )


if __name__ == "__main__":
    result = get_weather_vars("Бугульма")
    if result:
        (
            city,
            now_weather,
            now_temp,
            now_feels_like,
            now_humidity,
            now_pressure,
            now_wind_speed,
            now_wind_angle,
            warnings,
            tom_date,
            tom_weather,
            tom_temp_min,
            tom_temp_max_str,
            tom_feels_like,
            tom_wind_speed,
            tom_wind_angle,
        ) = result

        print(city, now_temp, now_feels_like, now_wind_angle, warnings)
