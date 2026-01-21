# Open both files using with statement
with open('a.txt', 'r') as source_file, open('b.txt', 'w') as destination_file:
    for line in source_file:          # Read line by line
        destination_file.write(line) # Write each line to new file

print("File copied successfully.")
