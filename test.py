from encryption import encrypt_message , decrypt_message

message = "Hello, World!"
encrypted_message = encrypt_message(message)
print(f"Encrypted message: {encrypted_message}")
decrypted_message = decrypt_message(encrypted_message)
print(f"Decrypted message: {decrypted_message}")