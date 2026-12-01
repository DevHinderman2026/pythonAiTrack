# Name: Russell Hinderman
# Date: December 1, 2026
# Program: tracks.py
# Description: Adds up the lengths of the tracks on a release.

# Input
count = int(input("How many tracks are on the release? "))

# Processing: a running total, one track at a time
total = 0.0
for i in range(1, count + 1):
    length = float(input(f"Length of track {i} in minutes: "))
    total = total + length

# Output
print()
print(f"Total length: {total:.2f} minutes")
