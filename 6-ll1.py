# Grammar:
# E  -> TE'
# E' -> +TE' | e
# T  -> FT'
# T' -> *FT' | e
# F  -> i | (E)

table = {
    ('E', 'i'): "TE'",
    ('E', '('): "TE'",

    ("E'", '+'): "+TE'",
    ("E'", ')'): "e",
    ("E'", '$'): "e",

    ('T', 'i'): "FT'",
    ('T', '('): "FT'",

    ("T'", '*'): "*FT'",
    ("T'", '+'): "e",
    ("T'", ')'): "e",
    ("T'", '$'): "e",

    ('F', 'i'): "i",
    ('F', '('): "(E)"
}

string = input("Enter input string : ") + '$'

i = 0
stack = ['$', 'E']
print(f"Stack \t\t Input \t\t Action")
print("------------------------------------")

while True:
    top = stack[-1]
    curr = string[i]

    stack_str = ''.join(stack)
    input_str = string[i:]

    # Accept
    if top=='$' and curr=='$':
        print(f"{stack_str} \t\t {input_str} \t\t Accept")
        break

    # Match terminal
    elif top == curr :
        print(f"{stack_str} \t\t {input_str} \t\t Match {curr}")
        stack.pop()
        i += 1
    
    # Reduce prodution
    elif (top, curr) in table:
        prod = table[(top, curr)]
        print(f"{stack_str} \t\t {input_str} \t\t {top}->{prod}")
        stack.pop()
        if prod != 'e':
            symbols = []
            j = 0
            while j < len(prod):
                if j+1 < len(prod) and prod[j+1]=="'":
                    symbols.append(prod[j:j+2])
                    j += 2
                else :
                    symbols.append(prod[j])
                    j += 1
            for s in reversed(symbols):
                stack.append(s)

    # Reject
    else : 
        print(f"{stack_str} \t\t {input_str} \t\t Reject")
        break