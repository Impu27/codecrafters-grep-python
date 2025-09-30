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
    anchored_start = False
    anchored_end = False

    # Handle ^
    if pattern.startswith("^"):
        anchored_start = True
        pattern = pattern[1:]

    # Handle $
    if pattern.endswith("$"):
        anchored_end = True
        pattern = pattern[:-1]

    tokens = tokenize(pattern)
    if len(input_line) < len(tokens):
        return False

    # If both ^ and $ are present, must match whole string
    if anchored_start and anchored_end:
        if len(input_line) != len(tokens):
            return False
        return all(match_token(input_line[j], token) for j, token in enumerate(tokens))

    # If only ^ present, check from start
    if anchored_start:
        return all(match_token(input_line[j], token) for j, token in enumerate(tokens))

    # If only $ present, check from end
    if anchored_end:
        start = len(input_line) - len(tokens)
        return all(match_token(input_line[start+j], token) for j, token in enumerate(tokens))

    # Otherwise, sliding window search
    for start in range(len(input_line) - len(tokens) + 1):
        ok = True
        for j, token in enumerate(tokens):
            if not match_token(input_line[start+j], token):
                ok = False
                break
        if ok:
            return True
    return False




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
