from app.ascii_art import (
    ascii_clear, ascii_clouds, ascii_rain,
    ascii_thunderstorm, ascii_snow, ascii_mist,
    ascii_unknown
)

def choose_ascii_art(main: str) -> str:
    main = main.lower()
    if "clear" in main:
        return ascii_clear()
    if "cloud" in main:
        return ascii_clouds()
    if "rain" in main or "drizzle" in main:
        return ascii_rain()
    if "thunder" in main:
        return ascii_thunderstorm()
    if "snow" in main:
        return ascii_snow()
    if "mist" in main or "fog" in main or "haze" in main:
        return ascii_mist()
    return ascii_unknown()

def choose_quote(main: str) -> str:
    main = main.lower()
    if "clear" in main:
        return "A bright day to ship some awesome code!"
    if "cloud" in main:
        return "Cloudy skies, perfect time to focus and build."
    if "rain" in main:
        return "Rain outside, but your productivity can still shine."
    if "thunder" in main:
        return "Stormy outside, keep your commits calm and clean."
    if "snow" in main:
        return "Snowy vibes – stay warm and keep learning."
    if "mist" in main or "fog" in main or "haze" in main:
        return "A little fog is fine, just don’t let your goals get foggy."
    return "Weather is weird, but your DevOps journey is on track."

def display_weather(data: dict, units: str):
    city = data["name"]
    main = data["main"]
    description = data["description"]
    temp = data["temp"]
    feels = data["feels_like"]
    humidity = data["humidity"]

    ascii_art = choose_ascii_art(main)
    quote = choose_quote(main)

    unit_symbol = "°C" if units == "metric" else "°F"

    print(ascii_art)
    print(f" City        : {city}")
    print(f" Condition   : {description.capitalize()} ({main})")
    print(f" Temperature : {temp}{unit_symbol}")
    print(f" Feels like  : {feels}{unit_symbol}")
    print(f" Humidity    : {humidity}%")
    print()
    print(f' "{quote}"\n')
