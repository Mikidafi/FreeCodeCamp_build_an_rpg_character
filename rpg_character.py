# You should have a function named create_character.
# The function should accept, in order, a character name followed by three stats: strength, intelligence, and charisma.
# The character name should be validated:
# If the character name is not a string, the function should return The character name should be a string.
# If the character name is an empty string, the function should return The character should have a name.
# If the character name is longer than 10 characters, the function should return The character name is too long.
# If the character name contains spaces, the function should return The character name should not contain spaces.

# The stats should also be validated:
# If one or more stats are not integers, the function should return All stats should be integers.
# If one or more stats are less than 1, the function should return All stats should be no less than 1.
# If one or more stats are more than 4, the function should return All stats should be no more than 4.
# If the sum of all stats is different than 7, the function should return The character should start with 7 points.
# If all values pass the verification, the function should return a string with four lines:
# the first line should contain the character name
# lines 2-4 should start with the stat abbreviation, STR, INT or CHA (in this order), then a space, and then a number of full dots (●) equal to the value of the stat, and a number of empty dots (○) to reach 10. Example: if the value of strength is 3 there must be 3 full dots followed by 7 empty dots. The dots are given in the editor.
# Here's the string that should be returned by create_character('ren', 4, 2, 1):

# Example Code
# ren
# STR ●●●●○○○○○○
# INT ●●○○○○○○○○
# CHA ●○○○○○○○○○
# NOTE: while str and int are common abbreviations for the stats, remember that those are reserved keywords in Python and should not be used as variable names.

# 
full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
        return "The character name should be a string"
    if not name:
        return "The character should have a name"
    if len(name) > 10:
        return "The character name is too long"
    if " " in name:
        return "The character name should not contain spaces"
    stats = [strength, intelligence, charisma]
    if not all(isinstance(s, int) for s in stats):
        return "All stats should be integers"
    if any(s < 1 for s in stats):
        return "All stats should be no less than 1"
    if any(s > 4 for s in stats):
        return "All stats should be no more than 4"
    if sum(stats) != 7:
        # return "The character should start with 7 points" 
        print("The character should start with 7 points" )
    def calculate(x,y):
        final = y - x
        return final
    sila = calculate(strength,10)
    intel = calculate(intelligence,10)
    char = calculate(charisma, 10)

    vysledok1 = calculate(sila,10)
    vysledok2 = calculate(intel,10)
    vysledok3 = calculate(char,10)
    
    return f"{name}\nSTR {full_dot * vysledok1}{empty_dot * sila}\nINT {full_dot * vysledok2}{empty_dot * intel}\nCHA {full_dot * vysledok3}{empty_dot * char}"
    # print(f"intelligence {full_dot * vysledok2}{empty_dot * intel}")     
    # print(f"charisma {full_dot * vysledok3}{empty_dot * char}")          

create_character("Michal", 3, 3, 2)




# full_dot = '●'
# def calculate(x,y):
#     final = y - x
#     return final

# vysledok = calculate(3,10)
# sila = 3

# print(f"strength {full_dot * sila}{empty_dot * vysledok}")     
    


    
    
    

    # if not all(s.isdigit() for s in stats):
    #   return "All stats should be integers."
    # else:
    #   print(strenght, intelligence, charisma)








