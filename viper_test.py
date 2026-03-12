# סקריפט בדיקה בסיסי לפרויקט ה-Viper
project_name = "Viper 300"

quantity = int(input("Enter quantity: "))
unit_cost = float(input("Enter unit cost ($): "))

total_cost = unit_cost * quantity
total_with_buffer = total_cost * 1.10

print(f"Project: {project_name}")
print(f"Total budget for {quantity} units is: ${total_cost:.2f}")
print(f"Total with 10% safety buffer: ${total_with_buffer:.2f}")