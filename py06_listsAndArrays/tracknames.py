# Name: Russell Hinderman
# Date: December 7, 2026
# Program: tracknames.py
# Description: Prints the tracks on Sensations by Russell Hinderman, numbered, and then the last track by its index.

# Processing: the track names, in order
tracks = ["Here we go", "Build up", "Sensations", "Mirror",
          "Tightening more", "Crash", "A dark lullaby", "A calm storm"]

# Output: every track, numbered starting at 1
print("SENSATIONS")
number = 1
for track in tracks:
    print(f"{number}. {track}")
    number = number + 1

# Output: the last track, using its index
last_index = len(tracks) - 1
print()
print(f"Last track, at index {last_index}: {tracks[last_index]}")
