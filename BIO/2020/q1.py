"""
I have no idea how this works

You'll have to ask my subconscious
"""

def den_to_roman(n):
    n = str(n)

    result = ""

    letters = "IVXLCDM"
    cases = {
             '0': [],
             '1': [[1, 1]],
             '2': [[1, 2]],
             '3': [[1, 3]],
             '4': [[1, 1], [2, 1]],
             '5': [[2, 1]],
             '6': [[2, 1], [1, 1]],
             '7': [[2, 1], [1, 2]],
             '8': [[2, 1], [1, 3]],
             '9': [[1, 1], [3, 1]]
             }

    shift = -1

    for letter in n[::-1]:
        temp = ""
        for pair1 in cases[letter]:
            temp += letters[pair1[0] + shift] * pair1[1]


        result = temp + result
        shift += 2

    return result

def look_and_say(n):
    result = ""
    last = ""
    count = 0

    for letter in n:
        if letter == last:
            count += 1
        else:
            result += den_to_roman(count) + last
            last = letter
            count = 1

    result += den_to_roman(count) + last

    return result

def solve(numeral, i):
    for _ in range(i):
        numeral = look_and_say(numeral)

    return numeral.count("I"), numeral.count("V")

print(solve("MMDCCCLXXXVIII", 50))
