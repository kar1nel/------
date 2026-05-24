def validate_brackets(code):
    stack = []

    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for symbol in code:
        if symbol in "([{":
            stack.append(symbol)

        elif symbol in ")]}":
            if len(stack) == 0:
                return False

            last = stack.pop()

            if last != pairs[symbol]:
                return False

    return len(stack) == 0


code = input("Введіть код: ")

print(validate_brackets(code))