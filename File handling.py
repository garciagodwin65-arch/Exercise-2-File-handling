#Prince Godwin R. Garcia
#Exercise 1: File Handling

try:
    note = input("Enter a note: ")

    with open("notes.txt", "w") as file:
        file.write(note)

    print("Note saved to notes.txt")

except Exception as e:
    print(f"An error occurred: {e}")



try:
    with open("notes.txt", "r") as file:
        content = file.read()

    print("-----Notes Content-----")
    print(content)

except FileNotFoundError:
    print("Error: notes.txt not found!")



try:
    new_note = input("Enter another note to append: ")
    with open("notes.txt", "a") as file:
        file.write("\n" + new_note)

    print("Note appended to notes.txt")

except Exception as e:
    print(f"An error occurred while appending: {e}")

try:
    with open("notes.txt", "r") as file:
        updated_content = file.read()
    
    print("-----Updated Notes Content-----")
    print(updated_content)

except FileNotFoundError:
    print("Error: notes.txt not found!")    








    
