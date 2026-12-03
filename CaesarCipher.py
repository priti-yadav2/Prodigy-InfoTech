def caesar_cipher(text, shift, mode): #technique that covert the readable text into the unreadable form.
    result = ""

    # Reverse the shift for decryption
    if mode == "decrypt":
        shift = -shift 

    for char in text:

        # Check uppercase letters
        if char.isupper():
            new_char = chr((ord(char) - 65 + shift) % 26 + 65) 
            #ord:- it converts the char into unique code (eg:- A = 65)
            #chr:- it converts the unique number into the character (eg:- 65 = A)
            result += new_char

        # Check lowercase letters
        elif char.islower():
            new_char = chr((ord(char) - 97 + shift) % 26 + 97)
            result += new_char

        # Keep spaces, numbers and special characters unchanged
        else:
            result += char

    return result


# Main program
print("===== CAESAR CIPHER PROGRAM =====")
print("1. Encryption")
print("2. Decryption")

choice = input("Enter your choice (1 or 2): ")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    encrypted_text = caesar_cipher(message, shift, "encrypt")
    print("Encrypted Message:", encrypted_text)

elif choice == "2":
    decrypted_text = caesar_cipher(message, shift, "decrypt")
    print("Decrypted Message:", decrypted_text)

else:
    print("Invalid choice! Please select 1 or 2.")
