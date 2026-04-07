name = "Shashi"
age=24
marks = [23, 91, 54, 55, ] 

for i in marks:
 print(f"Validating Data Point: {i}")


def analyze_number(num):
 """Calculates key statistics used in Data Science."""
 min_val = min(num)
 max_val = max(num)
 avg_val = sum(num) / len(num)

 return min_val, max_val, avg_val

results = analyze_number(marks)
print(f"\n--- Statistics Report ---")
print(f"Low: {results[0]} | High: {results[1]} | Average: {results[2]}")