"""
Recursion solution.

It's neat buuut surely inefficient.
(and not NASA approve)
"""

calls = 0

coins = [1, 2, 5, 10, 20, 50, 100, 200]

def check_combos(goal, coin_index):
    global calls
    calls += 1

    if coin_index == 0:
        return 1

    ways = goal // coins[coin_index]

    combos = 0
    for i in range(0, ways+1):
        combos += check_combos(goal - coins[coin_index]*i, coin_index-1)

    return combos

def solve():
    answer = check_combos(200, 7)
    print(answer)
    print(calls)

if __name__ == "__main__":
    solve()
