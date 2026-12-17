import os
from dotenv import load_dotenv
from cryptography.fernet import Fernet

load_dotenv()

key = os.getenv("MESSAGE_ENCRYPTION_KEY")

if not key:
    raise ValueError("Encryption key not found in .env file")

cipher = Fernet(key.encode())


def encrypt_message(message: str) -> str:
    encrypted = cipher.encrypt(message.encode())
    return encrypted.decode()


def decrypt_message(encrypted_message: str) -> str:
    decrypted = cipher.decrypt(encrypted_message.encode())
    return decrypted.decode()