line_number = 1

# Open the file
with open('story.txt', 'r') as file:
    for line in file:
        words = line.split()                 # Split line into words
        word_count = len(words)              # Count words
        print(f"Line {line_number}: {word_count} words")
        line_number += 1
