#!/bin/python3.12

def get_input():
    """Gets user input and processes, then outputs a keyword"""
    usr_keyword = input(f"Please enter a cypher keyword.\n (Press enter for a default grid.)\n> ")
    usr_keyword_set = set(usr_keyword)
    usr_keyword_newlist = list(usr_keyword_set)
    output_string = ''

    # Re-arrange the items in the set to match the order of the keyword.
    count = 0
    while count < len(usr_keyword_newlist):
        for char in usr_keyword:
            if char in usr_keyword_set:
                usr_keyword_newlist.remove(char)
                usr_keyword_newlist.insert(count, char)
            count+=1
    # Add each character to the output string.
    for char in usr_keyword_newlist:
        output_string += char
    return output_string

def move_char(keyword):
    """moves text in a string according to the keyword."""
    key_list = list(keyword.upper())
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    char_list = list(alphabet)


    count = 0
    while count < len(key_list):
        for char in key_list:
            if char in alphabet:

                char_list.remove(char)
                char_list.insert(count, char)
            count +=1
    string_list = []
    count = 0
    string = ''
    # prints the first line with the keyword at the beginning.
    for char in char_list:
            string += char
    string_list.append(string)
    # prints the remaining 25 lines in the grid.
    while count < 25:
        string = ''
        item = char_list.pop(0)
        char_list.append(item)
        for char in char_list:
            string += char
        count +=1
        string_list.append(string)

    return string_list

def cypher_grid():
    """Prints a cipher grid."""
    grid_strings = move_char(get_input())
    top_numbers = '   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |10 |11 |12 |13 |14 |15 |16 |17 |18 |19 |20 |21 |22 |23 |24 |25 |26 |'
    count = 1

    print(f"\n{top_numbers}")
    new_string = ''
    while count < 27:
        for string in grid_strings:
            for char in string:
                new_string += f"{char} | "
            if count >9:
                print(f"{count} | {new_string}")
            else:
                print(f"{count}  | {new_string}")    
            count +=1
            new_string = ''
    print(f"\n")

cypher_grid()