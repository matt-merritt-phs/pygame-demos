alphabet = ["a", "b", "c", "d", "e"]
shift = 2

message = "bad"
ciphertext = ""

for letter in message:
    position = alphabet.index(letter)
    shifted_position = (position + shift) % len(alphabet)
    ciphertext += alphabet[shifted_position]

print(ciphertext)