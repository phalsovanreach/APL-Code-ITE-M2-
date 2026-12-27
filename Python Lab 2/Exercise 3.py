saving = 50
interest = 5.6/100

for i in range(1, 31):
    saving += saving * interest

print(f"Total: {saving:.2f}")