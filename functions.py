import json

statuses = {
  1: "Planning",
  2: "In Progress",
  3: "Completed"
}

statusPriority = {
  "In Progress": 0,
  "Planning": 1,
  "Completed": 2
}

#Function to add an entry
def addEntry(categoryName, collection):
  title = input("\nEnter title: ")

  print("\n1. Planning\n2. In Progress\n3. Completed")

  try:
    statusChoice = int(input("\nInput the assigned number for the respective status: "))
  except ValueError:
    print("\nPlease pick a valid option (1,2,3)!")
    return

  if statusChoice in (1, 2, 3):
    status = statuses[statusChoice]

    entry = {
      "Title": title,
      "Category": categoryName,
      "Status": status,
      "Rating": 0
    }

    collection[categoryName].append(entry)

    with open("collection.json", "w") as file:
      json.dump(collection, file, indent=4)

    print("Entry added succesfully!")

  else:
    print("Invalid Status!")

#Function to edit existing entries
def editEntry(categoryName, collection):
  if len(collection[categoryName]) == 0:
    print("\nNo entries found ¯\_(ツ)_/¯")
    return

  else:
    for number, entry in enumerate(collection[categoryName], start=1):
      print(f"{number}. {entry["Title"]}")

  print("\nSelect the entry you would like to edit!")

  try:
    entryNumber = int(input("\nInput the entry number: "))
  except ValueError:
    print("\nThat's not a valid entry number cheeky boy!")
    return

  if 1 <= entryNumber <= len(collection[categoryName]):
    selectedEntry = collection[categoryName][entryNumber - 1]
    print(selectedEntry["Title"])
  else:
    print("\nInvalid entry number!")
    return

  print("\nWhat would you like to edit?\n1. Title\n2. Status\n3. Rating")

  try:
    editChoice = int(input("\nInput the assigned number for the respective choice: "))
  except ValueError:
    print("\nPlease pick a valid option (1,2,3)!")
    return

  if editChoice == 1:
    newTitle = input("Input updated title: ")
    selectedEntry["Title"] = newTitle

  elif editChoice == 2:
    print("\n1. Planning\n2. In Progress\n3. Completed")

    try:
      statusChoice = int(input("\nInput the assigned number for the updated status: "))
    except ValueError:
      print("\nPlease pick a valid option (1,2,3)!")
      return

    if statusChoice in (1, 2, 3):
      newStatus = statuses[statusChoice]
    else:
      print("\nInvalid status!")
      return

    selectedEntry["Status"] = newStatus

  elif editChoice == 3:
    try:
      rating = int(input("\nRate it from 1 to 10: "))
    except ValueError:
      print("\nThats not a valid rating!")
      return

    if 1 <= rating <= 10:
      selectedEntry["Rating"] = rating
    else:
      print("\nInvalid Rating!")
      return

  else:
    print("Invalid option!")
    return

  with open("collection.json", "w") as file:
    json.dump(collection, file, indent=4)

  print("Entry updated successfully!")

#Function to view existing list in respetive category
def viewList(categoryName, collection):
  viewChoice = 0

  while viewChoice != 5:
    print("\nWhat do you wanna see?\n1. Planning\n2. In Progress\n3. Completed\n4. All Entries\n5. Quit")

    try:
      viewChoice = int(input("\nInput the assigned number for the respective choice: "))
    except ValueError:
      print("\nThat's not an option bucko!")
      continue

    if viewChoice == 1:
      print("\nPlanning")
      for number, entry in enumerate(collection[categoryName], start=1):
        if entry["Status"] == "Planning":
          print(f"{number}. {entry["Title"]} | {entry["Status"]} | {entry["Rating"]}")

    elif viewChoice == 2:
      print("\nIn Progress")
      for number, entry in enumerate(collection[categoryName], start=1):
        if entry["Status"] == "In Progress":
          print(f"{number}. {entry["Title"]} | {entry["Status"]} | {entry["Rating"]}")

    elif viewChoice == 3:
      print("\nCompleted")
      for number, entry in enumerate(collection[categoryName], start=1):
        if entry["Status"] == "Completed":
          print(f"{number}. {entry["Title"]} | {entry["Status"]} | {entry["Rating"]}")

    elif viewChoice == 4:
      print("\nAll Entries")
      sortedEntries = sorted(
        collection[categoryName],
        key=lambda entry: statusPriority[entry["Status"]]
      )

      for number, entry in enumerate(sortedEntries, start=1):
        print(f"{number}. {entry["Title"]} | {entry["Status"]} | {entry["Rating"]}")

    elif viewChoice == 5:
      print("\nGoing back now!")

    else:
      print("Invalid Option!")

#Function to erase an entry from existence
def delEntry(categoryName, collection):
  pass
