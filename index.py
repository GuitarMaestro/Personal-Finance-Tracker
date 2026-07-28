





print("WELCOME TO THE FINANCIAL DASHBOARD")


user_income = int(input("State your current balance:  "))

gain_income = int(input("Income recieved this month:  "))

expenses = int(input("Expenses in this month:  "))

money_saved = gain_income - expenses

print("You have saved", money_saved)

savings = (money_saved / gain_income) * 100

print("Savings rate is:  ", savings, "%")

print("BELOW THERE ARE A LIST OF TRANSACTIONS PLEASE INPUT!")


transactions = []

print("Welcome to Transactions!!")

while True:
    name_expense = str(input("Enter the expense name:  "))
    amount = float(input("Enter the amount:  "))
    category = str(input("Enter category:  "))

    transaction = {
          "name": name_expense,
          "amount": amount,
          "category": category,
          }

    transactions.append(transaction)
    another_one = input("Add another transaction? Type (y/n): ").lower()

    if another_one != 'y':
         break

print("ALL TRANSACTIONS!!")

category_totals = {}

for transaction in transactions:
    category = transaction["category"]
    amount = transaction["amount"]

    if category in category_totals:
        category_totals[category] += amount

    else:
        category_totals[category] = amount


print("Category Spending")
for category, total in category_totals.items():
    print(f"{category}: ${total}")


category_high = max(category_totals,key=category_totals.get)

print("THE CATEGORY THAT IS MORE EXPENSIVE: ")

print(f"{category_high}: ${category_totals[category_high]}")