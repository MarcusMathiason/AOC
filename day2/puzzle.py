import operator

d = []
waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


def solve(input):
    print(f'Input: {input}')
    counter = 0

    for char in input:
        for i in range(len(waypoints)):
            counter = counter + 1
            index = counter % len(waypoints)
            if char == waypoints[index]:
                break
    return counter


def solve2(input):
    order = "rvbgyo"
    rearranged = []

    while len(input) > 0:
        curr_wypt = input.pop(
            find_most_valuable_starting_wypt_idx(input, order))
        rearranged.append(curr_wypt)
        start_order_idx = order.find(curr_wypt)
        for i in range(len(order)):
            wypt = order[(start_order_idx + i) % len(order)]
            while wypt in input:
                rearranged.append(input.pop(input.index(wypt)))
                print(f'Rearranged: {rearranged}')

    return rearranged


def find_most_valuable_starting_wypt_idx(input, order):
    for w in order:
        if w in input:
            return input.index(w)


with open("input.txt") as f:
    for line in f:
        d = line.strip('\n')

    # Part 1
    print(solve(d))

    # Part 2
    print(solve(solve2(list(d))))
