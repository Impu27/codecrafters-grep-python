import sys

# import pyparsing - available if you need it!
# import lark - available if you need it!

def single_match(char, token):
    #for tokens without +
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


def match_token(input_line, pos, token):
    """
    Match token starting at position `pos` in input_line.
    Return (matched?, new_pos).
    """
    # Handle quantifier +
    if token.endswith("+"):
        base = token[:-1]  # e.g. "a+" -> "a"
        count = 0
        while pos < len(input_line) and single_match(input_line[pos], base):
            pos += 1
            count += 1
        return (count >= 1, pos)
    else:
        if pos < len(input_line) and single_match(input_line[pos], token):
            return (True, pos + 1)
        return (False, pos)
    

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
        #looking for +
        if i < len(pattern) and pattern[i] == "+":
            token += "+"
            i += 1
        tokens.append(token)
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
    # Expand tokens for + quantifier
    expanded_tokens = []
    for i, token in enumerate(tokens):
        if token == "+" and i > 0:
            prev = expanded_tokens.pop()
            expanded_tokens.append((prev, "+"))  # store as tuple (token, "+")
        else:
            expanded_tokens.append(token)
    tokens = expanded_tokens

    def matches_at(start):
        """Try to match tokens starting at position `start` in input_line"""
        i = start
        for token in tokens:
            if isinstance(token, tuple) and token[1] == "+":  # handle quantifier
                subtoken = token[0]
                count = 0
                while i < len(input_line) and match_token(input_line[i], subtoken):
                    i += 1
                    count += 1
                if count == 0:  # must match at least once
                    return False
            else:
                if i >= len(input_line) or not match_token(input_line[i], token):
                    return False
                i += 1
        return True if not anchored_end else i == len(input_line)

    # Anchored at start
    if anchored_start:
        return matches_at(0)

    # Sliding search otherwise
    for start in range(len(input_line)):
        if matches_at(start):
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
