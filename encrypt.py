def main():
    source_choice = ""
    user_input = ""
    file_name = ""

    while True:
        source_choice = input("Enter 't' to type text or 'f' to use a text file: ").lower()
        if source_choice == 'f':
            while True:
                file_name = input("Enter the name of your text file: ")
                try:
                    with open(file_name, 'r') as file:
                        user_input = file.read()
                        break
                except FileNotFoundError:
                    print(f"Error: The file '{file_name}' was not found. Please try again.")
            break
        elif source_choice == 't':
            user_input = input("Enter the text: ")
            break
        else:
            print("Invalid choice. Please enter 't' or 'f'.")

    while True:
        process_choice = input("Would you like your text to be encrypted or decrypted? (e/d): ")

        if process_choice == 'e':
            processed_word = encrypt(user_input)
            if source_choice == 't':
                seperator = ""
                print(processed_word)
                print(seperator.join(processed_word))

            else:
                write_to_file(file_name, processed_word)
                print(f"Your encrypted message has been saved to '{file_name}'")
            break
        elif process_choice == 'd':
            processed_word = decrypt(user_input)
            if source_choice == 't':
                seperator = ""
                print(seperator.join(processed_word))
            else:
                write_to_file(file_name, processed_word)
                print(f"Your decrypted message has been saved to '{file_name}'")
            break
        else: print("Invalid choice! Please enter 'e' to encrypt or 'd' to decrypt")

# define the function write_to_file that writes in the user's file
# takes user input of the file name
def write_to_file(filename, data):
    with open(filename, 'w') as file:
        # opens the file as "file"
        file.write("".join(data))
        # writes text in the file

# define the encrypting function
#take user input
def encrypt(u_i):
    splitted = list(u_i)
    new_word = []
    #split the user input by character, create list new_word
    for i in range(len(splitted)):
        letter = splitted[i]
        number = ord(letter)
        #take ascii number of each character of user input
        number = number * 2
        #encrypt the user input by multiplying the original ascii number by 2
        new_letter = chr(number)
        #convert the number back into a new character
        new_word.append(new_letter)
        #append everything back into the new list
    return new_word

# define decrypting function
# take user input
def decrypt(use_inp):
    splitted = list(use_inp)
    new_word = []
    # split the user input by character, create list new_word
    for i in range(len(splitted)):
        letter = splitted[i]
        number = ord(letter)
        # take ascii number of each character of user input
        number = int(number/2)
        # decrypt the user input by dividing the original ascii number by 2
        new_letter = chr(number)
        # convert the number back into a new character
        new_word.append(new_letter)
        # append everything back into the new list
    return new_word

main()



#Sources/Citations
#w3schools: https://www.w3schools.com/python/python_file_open.asp
#

