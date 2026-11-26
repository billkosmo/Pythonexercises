# daily askhsh apo chat
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
expenses = {}
total = 0
total1 = 0
max = None
maxName = None
for i in days:
    exp = float(input(f"{i} expenses: "))
    expenses[i] = exp
    total += exp
    if exp > 20:
        total1 +=1
    if max == None or exp > max:
        max = exp
        maxName = i








mo = total/len(days)

print()
print("========== WEEKLY REPORT ==========")
print()

for key,value in expenses.items():
    print(f"{key}:{value : .0f}")


print()
print()

print(f"Total expenses: {total}")
print(f"Daily average: {mo}")
print(f"Days with expenses over 20$: {total1}")
print(f"most expensive day: {maxName} with {max}$ of expenses")
