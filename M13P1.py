# -*- coding: utf-8 -*-
"""
Created on Fri May  8 11:35:22 2026

@author: maria
"""

def display_names(names):
    for name in names:
        print(name)

def display_reverse(names):
    for i in range(len(names) - 1, -1, -1):
        print(names[i])

last_names = ["Smith", "Jones", "Brown", "Davis", "Wilson",
              "Taylor", "Anderson", "Thomas", "Moore", "Martin"]

print("Names:")
display_names(last_names)

print("\nNames in Reverse:")
display_reverse(last_names)