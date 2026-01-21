with open('employees.txt', 'r') as source, open('management.txt', 'w') as destination:
    for line in source:
        if 'Python' in line:          # Check keyword
            destination.write(line)

print("Lines containing 'Python' copied successfully.")
