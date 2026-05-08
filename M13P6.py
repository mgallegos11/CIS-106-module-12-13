# -*- coding: utf-8 -*-
"""
Created on Fri May  8 13:30:18 2026

@author: maria
"""

def load_players(filename):
    players = {}

    file = open(filename, "r")

    for line in file:
        data = line.split()
        name = data[0]
        average = float(data[1])
        players[name] = average

    file.close()
    return players

def display_players(players):
    print("Player\t\tBatting Average")
    print("------------------------------")

    for name in players:
        print(name, "\t\t", players[name])

players = load_players("players.txt")
display_players(players)