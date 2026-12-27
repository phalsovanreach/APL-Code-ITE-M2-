monthly_saving = 50
total_saving = 0

for i in range(1, 13):
    total_saving += monthly_saving
    print(f"Month {i}: {total_saving}")
print(f"Total: {total_saving}")