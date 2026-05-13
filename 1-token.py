keywords = ["main","int", "float", "char",
            "if", "else", "while", "for",
            "return", "printf", "scanf"]

print("Enter C Program (type END to stop):")
program = ""
while True:
    line = input()
    if line == "END":
        break
    program += line + "\n"

token = ""
i = 0
while i < len(program):
    ch = program[i]

    # Single line comment
    if ch == '/' and i + 1 < len(program) and program[i + 1] == '/':
        comment = "//"
        i += 2
        while i < len(program) and program[i] != '\n':
            comment += program[i]
            i += 1
        print("Comment -->", comment)

    # String
    elif ch == '"':
        string = ch
        i += 1
        while i < len(program) and program[i] != '"':
            string += program[i]
            i += 1
        if i < len(program):
            string += '"'
        print("String -->", string)

    # Operators, separators, spaces
    elif ch.isspace() or ch in "(){};,+-*/=<>":
        if token != "":
            # Keyword
            if token in keywords:
                print("Keyword -->", token)

            # Number
            elif token.isdigit():
                print("Number -->", token)

            # Identifier
            elif token[0].isalpha() or token[0] == '_':
                print("Identifier -->", token)

            # Invalid
            else:
                print("Invalid Token -->", token)

            token = ""

        # Operator
        if ch in "+-*/=<>":
            print("Operator -->", ch)

        # Punctuators
        elif ch in "(){};,":
            print("Punctuators -->", ch)

    else:
        token += ch
    i += 1