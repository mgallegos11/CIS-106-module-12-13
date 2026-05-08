# -*- coding: utf-8 -*-
"""
Created on Fri May  8 13:10:09 2026

@author: maria
"""


students = {
    "Smith": 85,
    "Jones": 92,
    "Brown": 78,
    "Davis": 88,
    "Wilson": 95
}

total = 0

print("Student\t\tGrade")
print("----------------------")

for name in students:
    print(name, "\t\t", students[name])
    total = total + students[name]

average = total / len(students)

print("----------------------")
print("Class Average:", average)