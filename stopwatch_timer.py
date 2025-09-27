"""
stopwatch_timer.py

Description:
This Python script acts as a simple stopwatch and countdown timer.
Users can choose to start a stopwatch to measure elapsed time or set a countdown timer.
The stopwatch shows the time elapsed in hours, minutes, and seconds.
The countdown timer alerts the user when time is up.

Usage:
1. Run the script in a Python environment.
2. Choose 'stopwatch' to measure elapsed time or 'timer' to set a countdown.
3. For a timer, enter the duration in seconds.
4. The script will display the running time or alert when the countdown ends.

Example:
$ python stopwatch_timer.py
Choose mode (stopwatch/timer): timer
Enter duration in seconds: 5
Time's up!
"""

import time

def stopwatch():
    print("Stopwatch started. Press Ctrl+C to stop.")
    start_time = time.time()
    try:
        while True:
            elapsed = int(time.time() - start_time)
            hours, remainder = divmod(elapsed, 3600)
            minutes, seconds = divmod(remainder, 60)
            print(f"\rElapsed Time: {hours:02}:{minutes:02}:{seconds:02}", end="")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopwatch stopped.")

def countdown_timer():
    try:
        seconds = int(input("Enter duration in seconds: "))
        for remaining in range(seconds, 0, -1):
            print(f"\rTime remaining: {remaining} seconds", end="")
            time.sleep(1)
        print("\nTime's up!")
    except ValueError:
        print("Invalid input! Please enter a numeric value.")

def main():
    mode = input("Choose mode (stopwatch/timer): ").strip().lower()
    if mode == "stopwatch":
        stopwatch()
    elif mode == "timer":
        countdown_timer()
    else:
        print("Invalid mode! Choose 'stopwatch' or 'timer'.")

if __name__ == "__main__":
    main()
