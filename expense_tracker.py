def add_expense():
  amount = input("Enter the expense amount: ")
  category = input("Enter the expense category: ")
  date = input("Enter the expense date (YYYY-MM-DD): ")
  description = input("Enter the expense description: ")

  file = open("expenses.txt", "a")
  file.write(f"{amount},{category},{date},{description}\n")
  file.write(amount + "," + category + "\n")
  file.close()
  print("Expense added successfully!")

def view_expenses():
   try:
     file = open("expenses.txt", "r")
     data = file.readlines()
     file.close()

     print("/n your Expenses:")
     for  line in data:
       amount, category = line.strip().split(",")
       print("Rs", amount, "Category", category)
     print()
   except:
    print("No Expenses Found. ")

def total_expenses():
 
 try:
    file = open("expenses.txt", "r")
    data = file.readlines()
    file.close()

    total = 0
    for line in data:
      amount, category = line.strip().split(",")
      print("Rs",amount, "Category", category)

      total += float(amount)
      print("Total Expenses: Rs", total)
    print()
 except:
   print("No Expenses Found. ")

while True:
  print("1. Add Expense")
  print("2. View Expenses")
  print("3. Total Expenses")
  print("4. Exit")

  choice = input("Enter your choice (1/2/3/4): ")
  if choice == "1":
    add_expense()
  elif choice == "2":
    view_expenses()
  elif choice == "3":
    total_expenses()
  elif choice == "4":
    print("Exiting the Expense Tracker. Goodbye!")
    break
  else:
    print("Invalid choice. Please select a valid option.")
    print()
1