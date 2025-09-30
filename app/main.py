import sys

# import pyparsing - available if you need it!
# import lark - available if you need it!

def match_token(char, token):
    if token == r"\d":
        return char.isdigit()
    elif token == r"\w":
        return char.isalnum() or char == "_"
    elif token.startswith("[^") and token.endswith("]"):
        forbidden = token[2:-1]
        return char not in forbidden
    elif token.startswith("[") and token.endswith("]"):
        allowed = token[1:-1]
        return char in allowed
    else:
        return char == token

    

def tokenize(pattern):
    tokens = []
    i = 0
    while i < len(pattern):
        if pattern[i] == "\\" and i + 1 < len(pattern):
            tokens.append(pattern[i:i+2])   # e.g. \d or \w
            i += 2
        elif pattern[i] == "[":
            j = i + 1
            while j < len(pattern) and pattern[j] != "]":
                j += 1
            tokens.append(pattern[i:j+1])   # whole [...] block
            i = j + 1
        else:
            tokens.append(pattern[i])       # literal
            i += 1
    return tokens



def match_pattern(input_line, pattern):
    anchored = False
    if pattern.startswith("^"):
        anchored = True
        pattern = pattern[1:]  # strip the ^

    tokens = tokenize(pattern)
    if len(input_line) < len(tokens):
        return False

    # Try matches
    if anchored:
        # only check from start
        return all(match_token(input_line[j], token) for j, token in enumerate(tokens))
    else:
        # sliding window search
        for start in range(len(input_line) - len(tokens) + 1):
            ok = True
            for j, token in enumerate(tokens):
                if not match_token(input_line[start+j], token):
                    ok = False
                    break
            if ok:
                return True
        return False



'''def match_pattern(input_line, pattern):
    if len(pattern) == 1:
        return pattern in input_line
    elif pattern == r"\d":
        return any(char.isdigit() for char in input_line)
    elif pattern == r"\w":
        return any(char.isalnum() or char == "_" for char in input_line)
    elif pattern.startswith("[^") and pattern.endswith("]"):
        forbidden_char = pattern[2:-1]
        return any(char not in forbidden_char for char in input_line)
    elif pattern.startswith("[") and pattern.endswith("]"):
        allowed_char = pattern[1:-1]
        return any(char in allowed_char for char in input_line)
    else:
        raise RuntimeError(f"Unhandled pattern: {pattern}")'''


def main():
    pattern = sys.argv[2]
    input_line = sys.stdin.read().rstrip("\n").rstrip("\r")

    if sys.argv[1] != "-E":
        print("Expected first argument to be '-E'")
        exit(1)

    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!", file=sys.stderr)

    # Uncomment this block to pass the first stage
    if match_pattern(input_line, pattern):
         exit(0)
    else:
         exit(1)


if __name__ == "__main__":
    main()
