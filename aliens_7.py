"""Encryption and decryption utilities using Fernet symmetric encryption."""
from typing import List, Tuple
from cryptography.fernet import Fernet


def encrypt_text(text: str) -> Tuple[List[bytes], List[bytes]]:
    """
    Encrypt a text string by splitting it into words and encrypting each word separately.
    
    Args:
        text: The input text to encrypt
        
    Returns:
        A tuple containing:
        - List of encrypted word bytes
        - List of corresponding encryption keys
    """
    words = text.split()
    keys: List[bytes] = []
    encrypted_words: List[bytes] = []
    
    for word in words:
        key = Fernet.generate_key()
        keys.append(key)
        cipher = Fernet(key)
        encrypted_words.append(cipher.encrypt(word.encode()))
    
    return encrypted_words, keys


def decrypt_text(encrypted_words: List[bytes], keys: List[bytes]) -> str:
    """
    Decrypt a list of encrypted words using corresponding keys.
    
    Args:
        encrypted_words: List of encrypted word bytes
        keys: List of corresponding encryption keys
        
    Returns:
        The decrypted text string
    """
    if len(encrypted_words) != len(keys):
        raise ValueError("Number of encrypted words must match number of keys")
        
    decrypted_words = []
    
    for encrypted_word, key in zip(encrypted_words, keys):
        cipher = Fernet(key)
        decrypted_words.append(cipher.decrypt(encrypted_word).decode())
    
    return ' '.join(decrypted_words)


