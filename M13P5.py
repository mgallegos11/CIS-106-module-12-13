# -*- coding: utf-8 -*-
"""
Created on Fri May  8 13:16:53 2026

@author: maria
"""

students = {
    "Smith": [85, 90, 88],
    "Jones": [92, 87, 95],
    "Brown": [78, 82, 80],
    "Davis": [88, 91, 86],
    "Wilson": [95, 93, 97]
}
def student_averages(students):
    averages = []
    for name in students:
        grades = students[name]
        avg = (grades[0] + grades[1] + grades[2]) / 3
        averages.append([name, avg])
    return averages
averages = student_averages(students)
grade1_total = 0
grade2_total = 0
grade3_total = 0

print("Student\t\tAverage")
print("----------------------")
for item in averages:
    print(item[0], "\t\t", round(item[1], 2))
for name in students:
    grade1_total = grade1_total + students[name][0]
    grade2_total = grade2_total + students[name][1]
    grade3_total = grade3_total + students[name][2]

grade1_avg = grade1_total / len(students)
grade2_avg = grade2_total / len(students)
grade3_avg = grade3_total / len(students)

print("\nClass Average for Grade 1:", round(grade1_avg, 2))
print("Class Average for Grade 2:", round(grade2_avg, 2))
print("Class Average for Grade 3:", round(grade3_avg, 2))