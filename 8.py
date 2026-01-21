with open('input.txt', 'r') as source, open('output.txt', 'w') as destination:
    for line in source:
        destination.write(line.upper())  # Convert to uppercase

print("Text converted to uppercase successfully.")
