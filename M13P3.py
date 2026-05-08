# -*- coding: utf-8 -*-
"""
Created on Fri May  8 11:51:10 2026

@author: maria
"""

def load_students(filename):

    names = []
    scores = []

    file = open("students.csv", "r")

    for line in file:
        data = line.strip().split(",")

        if len(data) == 2:
            names.append(data[0])
            scores.append(int(data[1]))

    file.close()

    return names, scores


def display_high_low(names, scores):

    high_var = 0
    high_index = 0

    low_var = 999
    low_index = 0

    for i in range(len(scores)):

        if scores[i] > high_var:
            high_var = scores[i]
            high_index = i

        if scores[i] < low_var:
            low_var = scores[i]
            low_index = i

    print("Highest Score:")
    print(names[high_index], high_var)

    print("\nLowest Score:")
    print(names[low_index], low_var)


# Main Program

names, scores = load_students("students.csv")

display_high_low(names, scores)