# Name: Russell Hinderman
# Date: December 1, 2026
# Program: tracktime.py
# Description: Turns a track length in seconds into minutes and seconds, like 3:25.


def seconds_to_time(seconds):
    """Purpose: turns a number of seconds into minutes and seconds.
    Parameter: seconds, a track length in seconds.
    Returns: text like 3:25."""
    minutes = seconds // 60
    leftover = seconds % 60
    return f"{minutes}:{leftover:02d}"


def main():
    """Purpose: asks for a track length and prints it as minutes and seconds.
    Parameters: none. Returns: nothing."""
    # Input
    title = input("Track title: ")
    seconds = int(input("Track length in seconds: "))

    # Output
    print()
    print(f"{title}: {seconds_to_time(seconds)}")


if __name__ == "__main__":
    main()
