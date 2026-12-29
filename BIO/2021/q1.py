from itertools import permutations

# 13:54
# 18:30 + cheated
# 21:00

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def check_pat(string):
    if len(string) == 1:
        print("YES")
        return True

    indexes = [alphabet.index(l) for l in string]
    
    for i in range(1, len(string)):
        if min(indexes[:i]) > max(indexes[i:]):
            print("YES")
            return True

    print("NO")
    return False

def main(s1, s2):
    check_pat(s1)
    check_pat(s2)
    check_pat(s1 + s2)

if __name__ == "__main__":
    main("DE", "C")
    print("DE", "C")

    main("A", "A")
    print("A", "A")

    main("A", "B")
    print("A", "B")

    main("B", "A")
    print("B", "A")

    main("AB", "CD")
    print("AB", "CD")

    main("BEFCD", "A")
    print("BEFCD", "A")

    main("GEA", "DBCF")
    print("GEA", "DBCF")

    main("EFCD", "GAB")
    print("EFCD", "GAB")

    main("ECBDFA", "LKJIHG")
    print("ECBDFA", "LKJIHG")

    main("BDIGEF", "HCA")
    print("BDIGEF", "HCA")

    main("JKHGIL", "ADFEBC")
    print("JKHGIL", "ADFEBC")
