mapping = {
    "._": "A", "_...": "B", "_._.": "C", "_..": "D", ".": "E",
    ".._.": "F", "__.": "G", "....": "H", "..": "I", ".___": "J",
    "_._": "K", "._..": "L", "__": "M", "_.": "N", "___": "O",
    ".__.": "P", "__._": "Q", "._.": "R", "...": "S", "_": "T",
    ".._": "U", "..._": "V", ".__": "W", "_.._": "X", "_.__": "Y",
    "__..": "Z"
}

encrypted = input().strip()

# memo[index] -> list of all decoded strings from index to end
memo = {}

def decode(index):
    if index == len(encrypted):
        return [""]

    if index in memo:
        return memo[index]

    results = []
    for code, letter in mapping.items():
        if encrypted.startswith(code, index):
            for suffix in decode(index + len(code)):
                results.append(letter + suffix)

    memo[index] = results
    return results

decoded_words = decode(0)
decoded_words.sort()

for word in decoded_words:
    print(word)
