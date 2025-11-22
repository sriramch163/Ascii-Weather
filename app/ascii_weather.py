#!/usr/bin/env python3

from app.weather_service import fetch_weather
from app.display import display_weather
from helpers import parse_args


def main():
    args = parse_args()
    data = fetch_weather(args.city, units=args.units)
    display_weather(data, units=args.units)


if __name__ == "__main__":
    main()
