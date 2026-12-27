# Name: Russell Hinderman
# Date: December 7, 2026
# Program: scores.py
# Description: Stores a list of scores and finds the highest, lowest, and average with its own loops.


def find_highest(scores):
    """Purpose: finds the highest score in a list.
    Parameter: scores, a list of whole numbers.
    Returns: the highest score."""
    highest = scores[0]
    for score in scores:
        if score > highest:
            highest = score
    return highest


def find_lowest(scores):
    """Purpose: finds the lowest score in a list.
    Parameter: scores, a list of whole numbers.
    Returns: the lowest score."""
    lowest = scores[0]
    for score in scores:
        if score < lowest:
            lowest = score
    return lowest


def calculate_average(scores):
    """Purpose: works out the average of a list of scores.
    Parameter: scores, a list of whole numbers.
    Returns: the total divided by the number of scores."""
    total = 0
    for score in scores:
        total = total + score
    return total / len(scores)


def main():
    """Purpose: asks for the scores, then prints the score stats.
    Parameters: none. Returns: nothing."""
    # Input
    count = int(input("How many scores? "))
    scores = []
    for i in range(1, count + 1):
        score = int(input(f"Score {i}: "))
        scores.append(score)

    # Processing
    highest = find_highest(scores)
    lowest = find_lowest(scores)
    average = calculate_average(scores)

    # Output
    print()
    print("Scores:", *scores)
    print("Highest:", highest)
    print("Lowest:", lowest)
    print(f"Average: {average:.2f}")


if __name__ == "__main__":
    main()
