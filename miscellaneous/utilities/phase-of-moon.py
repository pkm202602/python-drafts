#  phase-of-moon.py 
"""
to show current phase of moon today/ this moment 

This script uses only Python's built-in datetime and math libraries (no extra installations needed) to calculate the exact lunar cycle for your system's current date and time, displaying the moon phase name, emoji icon, illumination percentage, and lunar age in days.
"""
from datetime import datetime, timezone
import math


def get_moon_phase(dt=None):
    """Calculates the current moon phase, age in days, and illumination percentage."""
    if dt is None:
        dt = datetime.now(timezone.utc)
    elif dt.tzinfo is None:
        dt = dt.astimezone(timezone.utc)
    else:
        dt = dt.astimezone(timezone.utc)

    # Known New Moon reference: January 6, 2000 at 18:14 UTC
    known_new_moon = datetime(2000, 1, 6, 18, 14, 0, tzinfo=timezone.utc)
    synodic_month = 29.53058867  # Average length of a lunar cycle in days

    elapsed_days = (dt - known_new_moon).total_seconds() / 86400.0
    lunar_age = elapsed_days % synodic_month
    phase_fraction = lunar_age / synodic_month  # 0.0 to 1.0

    # Illumination percentage (0% at New Moon, 100% at Full Moon)
    illumination = (1 - math.cos(2 * math.pi * phase_fraction)) / 2 * 100

    # Determine the 8 standard moon phase names and icons
    if phase_fraction < 0.0338 or phase_fraction >= 0.9662:
        phase_name = "New Moon"
        icon = "🌑"
    elif phase_fraction < 0.2162:
        phase_name = "Waxing Crescent"
        icon = "🌒"
    elif phase_fraction < 0.2838:
        phase_name = "First Quarter"
        icon = "🌓"
    elif phase_fraction < 0.4662:
        phase_name = "Waxing Gibbous"
        icon = "🌔"
    elif phase_fraction < 0.5338:
        phase_name = "Full Moon"
        icon = "🌕"
    elif phase_fraction < 0.7162:
        phase_name = "Waning Gibbous"
        icon = "🌖"
    elif phase_fraction < 0.7838:
        phase_name = "Last Quarter (Third Quarter)"
        icon = "🌗"
    else:
        phase_name = "Waning Crescent"
        icon = "🌘"

    return {
        "phase_name": phase_name,
        "icon": icon,
        "lunar_age": lunar_age,
        "synodic_month": synodic_month,
        "illumination": illumination,
        "cycle_percent": phase_fraction * 100,
    }


def main():
    local_now = datetime.now().astimezone()
    info = get_moon_phase(local_now)

    print("\n" + "=" * 54)
    print("           CURRENT MOON PHASE TRACKER")
    print("=" * 54)
    print(f"  Date & Time  : {local_now.strftime('%A, %B %d, %Y at %I:%M:%S %p %Z')}")
    print("-" * 54)
    print(f"  Current Phase: {info['icon']}  {info['phase_name']}")
    print(f"  Illumination : {info['illumination']:.1f}%")
    print(f"  Lunar Age    : {info['lunar_age']:.2f} days (out of {info['synodic_month']:.2f} days)")
    print(f"  Cycle Done   : {info['cycle_percent']:.1f}%")
    print("=" * 54 + "\n")


if __name__ == "__main__":
    main()



