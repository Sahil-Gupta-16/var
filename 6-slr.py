# Grammar:
# E -> E+T | T
# T -> T*F | F
# F -> (E) | i

# SLR Parsing Table

action = {
    (0, 'i'): ('s', 5),
    (0, '('): ('s', 4),

    (1, '+'): ('s', 6),
    (1, '$'): ('acc',),

    (2, '+'): ('r', 2),
    (2, '*'): ('s', 7),
    (2, ')'): ('r', 2),
    (2, '$'): ('r', 2),

    (3, '+'): ('r', 4),
    (3, '*'): ('r', 4),
    (3, ')'): ('r', 4),
    (3, '$'): ('r', 4),

    (4, 'i'): ('s', 5),
    (4, '('): ('s', 4),

    (5, '+'): ('r', 6),
    (5, '*'): ('r', 6),
    (5, ')'): ('r', 6),
    (5, '$'): ('r', 6),

    (6, 'i'): ('s', 5),
    (6, '('): ('s', 4),

    (7, 'i'): ('s', 5),
    (7, '('): ('s', 4),

    (8, '+'): ('s', 6),
    (8, ')'): ('s', 11),

    (9, '+'): ('r', 1),
    (9, '*'): ('s', 7),
    (9, ')'): ('r', 1),
    (9, '$'): ('r', 1),

    (10, '+'): ('r', 3),
    (10, '*'): ('r', 3),
    (10, ')'): ('r', 3),
    (10, '$'): ('r', 3),

    (11, '+'): ('r', 5),
    (11, '*'): ('r', 5),
    (11, ')'): ('r', 5),
    (11, '$'): ('r', 5),
}

goto = {
    (0, 'E'): 1,
    (0, 'T'): 2,
    (0, 'F'): 3,

    (4, 'E'): 8,
    (4, 'T'): 2,
    (4, 'F'): 3,

    (6, 'T'): 9,
    (6, 'F'): 3,

    (7, 'F'): 10
}

# Productions
productions = {
    1: ('E', 'E+T'),
    2: ('E', 'T'),
    3: ('T', 'T*F'),
    4: ('T', 'F'),
    5: ('F', '(E)'),
    6: ('F', 'i')
}

string = input("Enter input string : ") + '$'

stack = [0]
i = 0

print("Stack\t\tInput\t\tAction")
print("------------------------------------------------")

while True:

    state = stack[-1]
    curr = string[i]

    stack_str = ' '.join(map(str, stack))
    input_str = string[i:]

    # Check action
    if (state, curr) in action:

        act = action[(state, curr)]

        # Shift
        if act[0] == 's':
            print(f"{stack_str}\t\t{input_str}\t\tShift {curr}")
            stack.append(curr)
            stack.append(act[1])
            i += 1

        # Reduce
        elif act[0] == 'r':

            prod_no = act[1]
            lhs, rhs = productions[prod_no]

            print(f"{stack_str}\t\t{input_str}\t\tReduce {lhs}->{rhs}")

            # Pop 2*len(rhs) items
            for _ in range(2 * len(rhs)):
                stack.pop()

            state = stack[-1]

            stack.append(lhs)
            stack.append(goto[(state, lhs)])

        # Accept
        elif act[0] == 'acc':
            print(f"{stack_str}\t\t{input_str}\t\tAccept")
            break

    else:
        print(f"{stack_str}\t\t{input_str}\t\tReject")
        break
