import json

# Task 1 — Read the inventory
# Open inventory.json using a with block and load its contents into a variable called inventory.
# Print the total number of books currently in the file.

with open("inventory.json", "r") as file:
    inventory = json.load(file)
print(f"Initial total number of books: {len(inventory)}")
for books in inventory:
    title = books["title"]
    author = books["author"]
    price = books["price"]
    print(f"Title: {title:<15} | Author: {author:<15} | Price: ${price}")


# Task 2 — Update and save Append new_book to the inventory list.
# Write the updated list back to inventory.json using a with block, with an indentation of 4 spaces.

new_book = {
    "title": "Atomic Habits",
    "author": "James Clear",
    "price": 14.99,
    "in_stock": True,
}

with open("inventory.json", "r") as file:
    inventory = json.load(file)

inventory.append(new_book)

with open("inventory.json", "w") as file:
    json.dump(inventory, file, indent=4)

# Task 3 — Display the inventory
# Read the updated file again and print each book's details in the following format:

print(f"=====  List of books after adding new book  =====")
with open("inventory.json", "r") as file:
    inventory = json.load(file)
for books in inventory:
    title = books["title"]
    author = books["author"]
    price = books["price"]
    print(f"Title: {title:<15} | Author: {author:<15} | Price: ${price}")
print(f"Total number of books: {len(inventory)}")