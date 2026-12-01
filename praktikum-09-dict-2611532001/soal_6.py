schedule = {
  "Monday": ["Algorithms", "Calculus"],
  "Tuesday": ["English"],
  "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
  "Thursday": ["Physics", "Calculus"],
  "Friday": ["Discrete Math"],
}
count = 0

for days in schedule:
  if len(schedule[days]) > count:
    count = len(schedule[days])
    day = days
print(f"Busiest day: {day} ({count} courses)")

count = 0
search = input("Search: ")
for days in schedule:
  if search in schedule[days]:
    count += 1
print(f"{search}: {count} days")