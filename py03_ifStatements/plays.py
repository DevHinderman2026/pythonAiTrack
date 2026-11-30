# Name: Russell Hinderman
# Date: November 30, 2026
# Program: plays.py
# Description: Labels a track as Slightly Popular, Popular, or Very Popular by its number of plays.

# Input
title = input("Track title: ")
plays = int(input("Number of plays: "))

# Processing
if plays < 20:
    label = "Slightly Popular"
elif plays < 30:
    label = "Popular"
else:
    label = "Very Popular"

# Output
print()
print(f"{title}: {label}")
