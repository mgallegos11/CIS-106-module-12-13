# -*- coding: utf-8 -*-
"""
Created on Fri May  8 11:38:57 2026

@author: maria
"""

def display_students(names, scores):
    print("Name\t\tScore")
    for i in range(len(names)):
        print(names[i], "\t\t", scores[i])

def display_students_reverse(names, scores):
    print("Name\t\tScore")
    for i in range(len(names) - 1, -1, -1):
        print(names[i], "\t\t", scores[i])

last_names = ["Smith", "Jones", "Brown", "Davis", "Wilson",
              "Taylor", "Anderson", "Thomas", "Moore", "Martin"]

exam_scores = [85, 92, 78, 88, 95, 73, 89, 91, 80, 87]

print("Students:")
display_students(last_names, exam_scores)

print("\nStudents in Reverse:")
display_students_reverse(last_names, exam_scores)