def calculate_average(marks):
    return round(sum(marks) / len(marks), 2)

students = {
    "John": [85, 78, 92],
    "Alice": [88, 79, 95],
    "Bob": [70, 75, 80]
}

averages = {}
top_student = ""
highest_avg = 0

for name, marks in students.items():
    avg = calculate_average(marks)
    averages[name] = avg
    if avg > highest_avg:
        highest_avg = avg
        top_student = name

print("Average Marks:", averages)
print("Top Performer:", top_student)
