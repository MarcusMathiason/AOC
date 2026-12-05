import operator

d = {}
with open("input1.txt") as f:
    for line in f:
        line = int(line.strip('\n'))
        if line in d.keys():
            d[line] = d[line] + 1
        else:
            d[line] = 1

    # Puzzle 1
    sorted_desc = sorted(d.items(), key=operator.itemgetter(1), reverse=True)
    ans = sorted_desc[0][0]*sorted_desc[1][0]*sorted_desc[2][0]
    print(f'Answer 1: {ans}')

    # Puzzle 2
    sorted_asc = sorted(d.items(), key=operator.itemgetter(1))
    ans = sorted_asc[0][0]*sorted_asc[1][0]*sorted_asc[2][0]
    print(f'Answer 2: {ans}')
