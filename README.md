# Morse Code Decoder (Ambiguous Decoding)

## Problem Statement
Alice encrypts messages using a custom dot (`.`) and dash (`_`) encoding scheme
(similar to Morse code).  
Due to variable-length encodings, a single encrypted string can decode into
multiple valid alphabetic strings.

The task is to generate **all possible valid decodings** of the encrypted
message and print them in **alphabetical (lexicographical) order**.

---

## Encoding Scheme

| Letter | Code | Letter | Code |
|------|------|------|------|
A | ._ | N | _.  
B | _... | O | ___  
C | _._. | P | .__.  
D | _.. | Q | __._  
E | . | R | ._.  
F | .._. | S | ...  
G | __. | T | _  
H | .... | U | .._  
I | .. | V | ..._  
J | .___ | W | .__  
K | _._ | X | _.._  
L | ._.. | Y | _.__  
M | __ | Z | __..

---

## Approach
- Use **recursion with memoization (dynamic programming)**
- At each index of the encrypted string:
  - Try all possible encodings that match the prefix
  - Recursively decode the remaining substring
- Memoization avoids recomputation of overlapping subproblems
- Final results are sorted alphabetically before printing

---

## Algorithm
1. Read encrypted input from **STDIN**
2. Recursively generate all valid decodings
3. Store intermediate results using memoization
4. Sort and print all decoded strings

---

## Time & Space Complexity
- **Time Complexity:** Exponential in worst case (optimized using memoization)
- **Space Complexity:** O(N × K), where  
  - `N` = length of encrypted string  
  - `K` = number of valid decodings

---

## How to Run

```bash
python solution.py
