n = int(input("Enter no of productions : "))

grammar = {}
print("Enter Grammar : ")
for i in range(n):
    prod = input().replace(" ", "")
    left = prod.split("->")[0]
    right = prod.split("->")[1]

    grammar[left] = right.split("|")

def find_first(symbol):
    first = []

    # terminal
    if not symbol.isupper():
        first.append(symbol)
        return first

    for rule in grammar[symbol]:
        i = 0
        while i < len(rule):
            curr = rule[i]
            # terminal
            if not curr.isupper():
                if curr not in first:
                    first.append(curr)
                break

            # non terminal
            result = find_first(curr)
            for r in result:
                if r != 'e' and r not in first:
                    first.append(r)

            # epsilon present
            if "e" in result:
                i += 1
                if i == len(rule):
                    if "e" not in first:
                        first.append('e')
            else:
                break
    return first


def find_follow(symbol):
    follow = []

    start_symbol = list(grammar.keys())[0]
    if symbol == start_symbol:
        follow.append('$')

    for left in grammar:
        for rule in grammar[left]:
            for i in range(len(rule)):
                if rule[i] == symbol:
                    # symbol not at end
                    if i + 1 < len(rule):
                        j = i + 1
                        all_epsilon = True
                        while j < len(rule):
                            next_symbol = rule[j]

                            # terminal
                            if not next_symbol.isupper():
                                if next_symbol not in follow:
                                    follow.append(next_symbol)
                                all_epsilon = False
                                break
                            # non terminal
                            first_next = find_first(next_symbol)
                            for f in first_next:
                                if f != 'e' and f not in follow:
                                    follow.append(f)

                            # epsilon absent
                            if "e" not in first_next:
                                all_epsilon = False
                                break
                            # epsilon present
                            j += 1

                        # all remaining derive epsilon
                        if all_epsilon:
                            if left != symbol:
                                result = find_follow(left)
                                for r in result:
                                    if r not in follow:
                                        follow.append(r)

                    # symbol at end
                    else:
                        if left != symbol:
                            result = find_follow(left)
                            for r in result:
                                if r not in follow:
                                    follow.append(r)
    return follow

for nt in grammar:
    follow = find_follow(nt)
    print(f"FOLLOW({nt}) = {{ ", end="")
    for i in range(len(follow)):
        print(follow[i], end="")
        if i != len(follow)-1:
            print(", ", end="")
    print(" }")