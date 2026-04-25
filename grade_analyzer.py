
scores = [88, 45, 92, 67, 73, 95, 81,56, 78, 100, 62, 85, 90, 38, 71]

new_score = 0


average = sum(scores) / len(scores)
passing_grades = 0
failing_grades = 0
for score in scores:
    if score >= 60:
        passing_grades+=1 # So we count how many grades passed
    else:
        failing_grades+=1 # So we count how many grades failed
passing_percentage = passing_grades * 100 /len(scores) #calculating class passing percentage
failing_percentage = failing_grades * 100 /len(scores)

print("===Grade Analyzer===")
print(f"\nTotal scores: {len(scores)}")
print(f"Average: {average:.1f}")
print(f"Passing: {passing_grades} | ({passing_percentage:.1f}%)")
print(f"Passing: {failing_grades} | ({failing_percentage:.1f}%)")
print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")
print("\nGrade Distribution:")

distribution = {       # A dict for categorization, tracking and distribtuion
    "A": 0,                 # 90 - 100
    "B": 0,                 # 80 - 89
    "C": 0,                 # 70 - 79
    "D": 0,                 # 60 - 69
    "F": 0,                 # <60
}

for score in scores:          # A loop to count how many we have of each grade
    if score >= 90:  
        distribution["A"] +=1
    elif score >= 80:
        distribution["B"] +=1
    elif score >= 70:
        distribution["C"] +=1
    elif score >= 60:
        distribution["D"] +=1
    else:
        distribution["F"] +=1

for grade, how_many in distribution.items(): #Distribution output
    print(f"{grade}:  {how_many} students")

# Giving the user the option to add more
while True:
    print("---Add More Scores---")
    new_score = input("Enter a score (or 'done' to finish): ")
    new_average = sum(scores) / len(scores)
    if new_score.lower() == 'done':
        print (f"\nFinal average: {new_average:.1f}")
        break
    elif new_score.isdigit() and int(new_score) >= 0:
        scores.append(int(new_score))
        print(f"added number: {scores[-1]}")
        print(f"Updated average: {new_average:.1f}")
        continue
    else:
        print("Invalid input. Try again")
        continue

