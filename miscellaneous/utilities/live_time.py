
#  live_time.py 
# to show time with seconds.


from datetime import datetime
import time


def show_live_clock():
    print("Live Digital Clock (Press Ctrl+C to stop)\n")
    try:
        while True:
            now = datetime.now()
            # 12-hour format with AM/PM and 24-hour format with seconds
            time_12 = now.strftime("%I:%M:%S %p")
            time_24 = now.strftime("%H:%M:%S")
            date_str = now.strftime("%A, %B %d, %Y")

            print(
                f"\r  {date_str}  |  {time_12}  ({time_24})",
                end="",
                flush=True,
            )
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nClock stopped.")


if __name__ == "__main__":
    show_live_clock()


