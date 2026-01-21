line_count = 0

with open('story.txt', 'r') as file:
    for line in file:
        line_count += 1

print("Total number of lines:", line_count)
