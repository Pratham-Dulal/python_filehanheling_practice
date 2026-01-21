with open('numbers.txt', 'r') as source, open('squared.txt', 'w') as destination:
    for line in source:
        number = int(line.strip())           # Convert string to int
        square = number ** 2                 # Calculate square
        destination.write(str(square) + '\n')  # Write result

print("Squares written to squared.txt.")
