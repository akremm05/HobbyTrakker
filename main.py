import json
import functions

try:
  with open("collection.json", "r") as file:
    collection = json.load(file)
except FileNotFoundError:
  collection = {
    "Games": [],
    "Media": [],
    "Books": []
  }

categories = {
  1: "Games",
  2: "Media",
  3: "Books"
}

running = False
startupChoice = 0

while startupChoice not in (1,2):
  print("\nWelcome to the Hobby Trakker!\n1. Start\n2. Exit")
  try:
    startupChoice = int(input("\nInput 1 to Start or 2 to Quit: "))
  except ValueError:
    print("\nPlease enter either 1 or 2!")

if startupChoice == 1:
  running = True
  while running == True:
    print("\nSelect a category:\n1. Games\n2. Media\n3. Books\n4. Exit")

    try:
      category = int(input("\nInput the assigned number for the respective category: "))
    except ValueError:
      print("Please pick a valid option (1,2,3,4)!")
      continue

    if category == 4:
      print("\nShutting Down :>")
      running = False

    elif category in (1, 2, 3):
      categoryName = categories[category]

      inCategory = True
      while inCategory == True:
        print(f"{categoryName} Menu")
        print("\n1. Add Entry\n2. Edit Entry\n3. View Entry\n4. Delete Entry\n5. Back to Main Menu")

        try:
          action = int(input("\nInput the assigned number for the respective action: "))
        except ValueError:
          print("Please pick a valid option (1,2,3,4,5)!")
          continue

        if action == 1:
          functions.addEntry(categoryName, collection)
        elif action == 2:
          functions.editEntry(categoryName, collection)
        elif action == 3:
          functions.viewList(categoryName, collection)
        elif action == 4:
          functions.delEntry(categoryName, collection)
        elif action == 5:
          inCategory = False
        else:
          print("Invalid option!")
    else:
      print("Invalid category!")

elif startupChoice == 2:
  print("\nShutting Down :>")

else:
  print("\nInvalid Option!")
