def extract_firstwords(filename):
    first_words = []

    # Open the file in read mode
    with open(filename, 'r') as file:
        for line in file:
            words = line.split()        # Split line into words
            if words:                   # Check if line is not empty
                first_words.append(words[0])  # Add first word

    return first_words


# Function call and print result
result = extract_firstwords('sample.txt')
print(result)
