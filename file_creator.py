name = input("What's your name? \n")
color = input("whats your fav color? \n")
with open('example.txt', 'w') as file: 

    file.write(f"{name} created this file")
    file.write(f"{color} is their fav color")