word = input("Enter a string: ")
character = input("Enter a character: ")
 
position = -1
for i in range(len(word)):
    if word[i] == character:
        position = i
        break
 
if position == -1:
    print("Character not found.")
else:
    print("Character found at index:", position)
 
print("Uppercase:", word.upper())
print("Lowercase:", word.lower())
print("Length:", len(word))
