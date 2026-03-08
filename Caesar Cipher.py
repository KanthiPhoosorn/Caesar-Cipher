def caesar_cipher(text, shift, mode):
    result = ""
    
    if mode == "decrypt":
        shift = -shift
    
    for char in text:
        if char.isalpha():
            # Keep uppercase or lowercase
            base = ord('A') if char.isupper() else ord('a')
            # Shift the letter
            shifted = (ord(char) - base + shift) % 26 + base
            result += chr(shifted)
        else:
            # Keep spaces, numbers, symbols as is
            result += char
    
    return result


def main():
    print("=" * 40)
    print("   🔐 Caesar Cipher by Kanthi Phoosorn")
    print("=" * 40)
    
    while True:
        print("\n1. Encrypt")
        print("2. Decrypt")
        print("3. Brute Force (crack all shifts)")
        print("4. Exit")
        
        choice = input("\nChoose option: ")
        
        if choice == "1":
            text = input("Enter text to encrypt: ")
            shift = int(input("Enter shift number (1-25): "))
            result = caesar_cipher(text, shift, "encrypt")
            print(f"\n✅ Encrypted: {result}")
            
        elif choice == "2":
            text = input("Enter text to decrypt: ")
            shift = int(input("Enter shift number (1-25): "))
            result = caesar_cipher(text, shift, "decrypt")
            print(f"\n✅ Decrypted: {result}")
            
        elif choice == "3":
            text = input("Enter text to brute force: ")
            print("\n🔍 All possible decryptions:")
            print("-" * 40)
            for i in range(1, 26):
                result = caesar_cipher(text, i, "decrypt")
                print(f"Shift {i:2d}: {result}")
                
        elif choice == "4":
            print("\nGoodbye! 👋")
            break
        else:
            print("Invalid option!")

main()