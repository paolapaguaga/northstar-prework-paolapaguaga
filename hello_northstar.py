weekly_sales = {
    "North":   14200,
    "South":    9100,
    "East":    16700,
    "West":    10800,
    "Central": 12400,
}

def calculate_total(weekly_sales):
    return sum(weekly_sales.values())

def calculate_average(weekly_sales):
    total = calculate_total(weekly_sales)
    count = len(weekly_sales)
    return total / count

def calculate_min(weekly_sales):
    return min(weekly_sales.values())

def calculate_max(weekly_sales):
    return max(weekly_sales.values())

def is_above_average(sales, average):
    if sales >= average:
        return "Above average"
    else:
        return "Below average"

print ("Northstar Weekly Sales Report")
print ("------------------------------------------")

average = calculate_average(weekly_sales)

for region, sales in weekly_sales.items():
    print(region, ":", sales, is_above_average(sales, average))

print("Summary")

print("Total", calculate_total(weekly_sales))
print("Average", calculate_average(weekly_sales))
print("Highest week", max(weekly_sales.values()))
print("Lowest week", min(weekly_sales.values()))

with open("region_summary_report.txt", "w") as f:
    f.write("Northstar Region Summary Report\n")
    f.write("---------------------------\n")
    for week, sales in weekly_sales.items():
        f.write(f"{week}: {sales}\n")
    f.write("\n")
    f.write(f"Total: {calculate_total(weekly_sales)}\n")
    f.write(f"Average: {calculate_average(weekly_sales)}\n")
    f.write(f"Highest week: {max(weekly_sales.values())}\n")
    f.write(f"Lowest week: {min(weekly_sales.values())}\n")
    
