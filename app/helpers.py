import os
import sys
import argparse


def get_api_key() -> str:
    """Read API key from environment variable."""
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        print("[ERROR] OPENWEATHER_API_KEY is not set.", file=sys.stderr)
        sys.exit(1)
    return api_key


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="ASCII Weather App – show weather in ASCII art."
    )
    parser.add_argument(
        "city",
        type=str,
        help="City name. Example: 'Chennai' or 'New York'",
    )
    parser.add_argument(
        "--units",
        choices=["metric", "imperial"],
        default="metric",
        help="Units: 'metric'=°C, 'imperial'=°F",
    )
    return parser.parse_args()
