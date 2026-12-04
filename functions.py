statuses = {
  1: "Planned",
  2: "In Progress",
  3: "Completed"
}

#Function to add an entry
def addEntry(categoryName, collection):
  title = input("Enter title: ")

  print("1. Planned\n2. In Progress\n3. Completed")

  try:
    statusChoice = int(input("Input the assigned number for the respective status: "))
  except ValueError:
    print("Please pick a valid option (1,2,3)!")
    return

  if statusChoice in (1, 2, 3):
    status = statuses[statusChoice]

    entry = {
      "Title": title,
      "Category": categoryName,
      "Status": status,
      "Rating": None
    }

    collection[categoryName].append(entry)
    print(collection)
    print("Entry added succesfully!")

  else:
    print("Invalid Status!")
    pass

#Function to edit existing entries
def editEntry(categoryName, collection):
  pass

#Function to view existing list in respetive category
def viewList(categoryName, collection):
  pass

#Function to erase an entry from existence
def delEntry(categoryName, collection):
  pass
