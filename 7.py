message = input("Enter your message: ")

with open('history.log', 'a') as file:
    file.write(message + '\n')   # Add message on new line

print("Message added to history.log.")
