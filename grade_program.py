#!/usr/bin/env python3
# Created By: Emmanuella Taiwo
# created on 2nd december, 2026
# This program get the grade of a student and prints out the corresponding grade percentage


def calc_mark(level):
    # this function calculates the grade percentage based on the level of the student
    if level == "4+":
        percentage = 97
    elif level == "4":
        percentage = 90
    elif level == "4-":
        percentage = 83
    elif level == "3+":
        percentage = 78
    elif level == "3":
        percentage = 75
    elif level == "3-":
        percentage = 71
    elif level == "2+":
        percentage = 68
    elif level == "2":
        percentage = 65
    elif level == "2-":
        percentage = 61
    elif level == "1+":
        percentage = 58
    elif level == "1":
        percentage = 55
    elif level == "1-":
        percentage = 51
    elif level == "R":
        percentage = 25
    else:
        percentage = -1
    return percentage


def main():
    # this function gets the level of the student from the user and calls the calc_mark function
    user_level = input("Enter the level of the student: ")
    percentage = calc_mark(user_level)
    if percentage == -1:
        print("Invalid level entered.")
    else:
        print(f"level {user_level} has a middle percentage of {percentage}%.")


if __name__ == "__main__":
    main()
