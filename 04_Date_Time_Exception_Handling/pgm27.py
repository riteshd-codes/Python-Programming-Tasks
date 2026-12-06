try:
    filename = input("Enter file name: ")
    file = open(filename, "r")
    text = file.read()
    file.close()
 
    if text.strip() == "":
        raise ValueError("File does not contain any text.")
 
    count = 0
    for character in text:
        if character.lower() in "aeiou":
            count = count + 1
 
    print("Number of vowels:", count)
 
except FileNotFoundError:
    print("Error: File not found.")
 
except ValueError as error:
    print("Error:", error)
