with open("input.txt", encoding="utf-8") as f:
    instructions = [token.strip("[]") for token in f.read().split()]

