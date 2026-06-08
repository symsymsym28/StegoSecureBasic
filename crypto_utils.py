# AES-GCM helper functions go here
import os

from cryptography.hazmat.primitives.kdf.pbkdf2 import (
    PBKDF2HMAC
)

from cryptography.hazmat.primitives import (
    hashes
)

from cryptography.hazmat.primitives.ciphers.aead import (
    AESGCM
)

from config import (
    PBKDF2_ITERATIONS,
    KEY_LENGTH,
    SALT_LENGTH,
    AES_NONCE_LENGTH
)


# =====================================
# KEY DERIVATION
# =====================================

def derive_key(
        password: str,
        salt: bytes
):

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_LENGTH,
        salt=salt,
        iterations=PBKDF2_ITERATIONS
    )

    return kdf.derive(
        password.encode()
    )


# =====================================
# ENCRYPTION
# =====================================

def encrypt_message(
        plaintext: str,
        password: str
):

    salt = os.urandom(
        SALT_LENGTH
    )

    key = derive_key(
        password,
        salt
    )

    nonce = os.urandom(
        AES_NONCE_LENGTH
    )

    aes = AESGCM(key)

    ciphertext = aes.encrypt(
        nonce,
        plaintext.encode(),
        None
    )

    payload = (
        salt +
        nonce +
        ciphertext
    )

    return payload


# =====================================
# DECRYPTION
# =====================================

def decrypt_message(
        payload: bytes,
        password: str
):

    salt = payload[:16]

    nonce = payload[16:28]

    ciphertext = payload[28:]

    key = derive_key(
        password,
        salt
    )

    aes = AESGCM(
        key
    )

    plaintext = aes.decrypt(
        nonce,
        ciphertext,
        None
    )

    return plaintext.decode()