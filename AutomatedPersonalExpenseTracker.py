import csv

def calculate_total_expenses():
    with open('ExpenseSheet - Sheet1.csv', mode='r') as file:
        csv_reader = csv.reader(file)
        
        total = 0.0
        next(csv_reader)  # Skip the header row
        for row in csv_reader:
            total += float(row[4])  # Assuming the amount is in the 5th column

    return total

print(f'Total Expenses: ${calculate_total_expenses():.2f}')