import os
import hashlib
import hmac
from base64 import b64encode, b64decode
from binascii import hexlify, unhexlify
import time
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import bcrypt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

class CryptoAlgorithms:
    """Collection of cryptographic algorithm implementations"""
    
    # ============ CAESAR CIPHER ============
    @staticmethod
    def caesar_encrypt(text, shift):
        """Encrypt text using Caesar cipher"""
        result = ""
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            else:
                result += char
        return result
    
    @staticmethod
    def caesar_decrypt(text, shift):
        """Decrypt Caesar cipher"""
        return CryptoAlgorithms.caesar_encrypt(text, -shift)
    
    @staticmethod
    def caesar_brute_force(ciphertext):
        """Brute force Caesar cipher - try all 26 shifts"""
        results = []
        for shift in range(26):
            decrypted = CryptoAlgorithms.caesar_decrypt(ciphertext, shift)
            results.append({
                'shift': shift,
                'text': decrypted
            })
        return results
    
    # ============ VIGENÈRE CIPHER ============
    @staticmethod
    def vigenere_encrypt(text, key):
        """Encrypt text using Vigenère cipher"""
        result = ""
        key = key.upper()
        key_index = 0
        
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                shift = ord(key[key_index % len(key)]) - 65
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
                key_index += 1
            else:
                result += char
        
        return result
    
    @staticmethod
    def vigenere_decrypt(text, key):
        """Decrypt Vigenère cipher"""
        result = ""
        key = key.upper()
        key_index = 0
        
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                shift = ord(key[key_index % len(key)]) - 65
                result += chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset)
                key_index += 1
            else:
                result += char
        
        return result
    
    # ============ AES ENCRYPTION ============
    @staticmethod
    def aes_encrypt(text, key, mode='CBC'):
        """Encrypt text using AES"""
        # Ensure key is correct length
        key_bytes = key.encode() if isinstance(key, str) else key
        
        # Pad key to valid AES length
        valid_lengths = [16, 24, 32]
        if len(key_bytes) < 16:
            key_bytes = key_bytes + b'\0' * (16 - len(key_bytes))
        elif len(key_bytes) < 24:
            key_bytes = key_bytes + b'\0' * (24 - len(key_bytes))
        elif len(key_bytes) < 32:
            key_bytes = key_bytes + b'\0' * (32 - len(key_bytes))
        else:
            key_bytes = key_bytes[:32]
        
        # Pad plaintext
        plaintext = text.encode() if isinstance(text, str) else text
        block_size = 16
        padding_length = block_size - (len(plaintext) % block_size)
        plaintext += bytes([padding_length] * padding_length)
        
        # Generate random IV
        iv = os.urandom(16)
        
        # Encrypt
        if mode == 'CBC':
            cipher = Cipher(algorithms.AES(key_bytes), modes.CBC(iv), backend=default_backend())
        elif mode == 'ECB':
            cipher = Cipher(algorithms.AES(key_bytes), modes.ECB(), backend=default_backend())
        else:  # CTR
            cipher = Cipher(algorithms.AES(key_bytes), modes.CTR(iv), backend=default_backend())
        
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(plaintext) + encryptor.finalize()
        
        # Return IV + ciphertext in base64
        return b64encode(iv + ciphertext).decode()
    
    @staticmethod
    def aes_decrypt(ciphertext, key, mode='CBC'):
        """Decrypt AES encrypted text"""
        # Ensure key is correct length
        key_bytes = key.encode() if isinstance(key, str) else key
        
        # Pad key to valid AES length
        if len(key_bytes) < 16:
            key_bytes = key_bytes + b'\0' * (16 - len(key_bytes))
        elif len(key_bytes) < 24:
            key_bytes = key_bytes + b'\0' * (24 - len(key_bytes))
        elif len(key_bytes) < 32:
            key_bytes = key_bytes + b'\0' * (32 - len(key_bytes))
        else:
            key_bytes = key_bytes[:32]
        
        try:
            # Decode base64
            data = b64decode(ciphertext)
            iv = data[:16]
            encrypted = data[16:]
            
            # Decrypt
            if mode == 'CBC':
                cipher = Cipher(algorithms.AES(key_bytes), modes.CBC(iv), backend=default_backend())
            elif mode == 'ECB':
                cipher = Cipher(algorithms.AES(key_bytes), modes.ECB(), backend=default_backend())
            else:  # CTR
                cipher = Cipher(algorithms.AES(key_bytes), modes.CTR(iv), backend=default_backend())
            
            decryptor = cipher.decryptor()
            plaintext = decryptor.update(encrypted) + decryptor.finalize()
            
            # Remove padding
            padding_length = plaintext[-1]
            plaintext = plaintext[:-padding_length]
            
            return plaintext.decode()
        except Exception as e:
            return f"Decryption failed: {str(e)}"
    
    # ============ RSA ENCRYPTION ============
    @staticmethod
    def rsa_generate_keys(key_size=2048):
        """Generate RSA public/private key pair"""
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=key_size,
            backend=default_backend()
        )
        public_key = private_key.public_key()
        
        # Serialize keys to PEM format
        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ).decode()
        
        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ).decode()
        
        return {
            'public_key': public_pem,
            'private_key': private_pem,
            'key_size': key_size
        }
    
    @staticmethod
    def rsa_encrypt(plaintext, public_key_pem):
        """Encrypt using RSA public key"""
        try:
            public_key = serialization.load_pem_public_key(
                public_key_pem.encode(),
                backend=default_backend()
            )
            
            ciphertext = public_key.encrypt(
                plaintext.encode(),
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            
            return b64encode(ciphertext).decode()
        except Exception as e:
            return f"Encryption failed: {str(e)}"
    
    @staticmethod
    def rsa_decrypt(ciphertext, private_key_pem):
        """Decrypt using RSA private key"""
        try:
            private_key = serialization.load_pem_private_key(
                private_key_pem.encode(),
                password=None,
                backend=default_backend()
            )
            
            encrypted_data = b64decode(ciphertext)
            plaintext = private_key.decrypt(
                encrypted_data,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            
            return plaintext.decode()
        except Exception as e:
            return f"Decryption failed: {str(e)}"
    
    # ============ HASHING ALGORITHMS ============
    @staticmethod
    def hash_md5(text):
        """Generate MD5 hash (demonstrate weakness)"""
        return hashlib.md5(text.encode()).hexdigest()
    
    @staticmethod
    def hash_sha256(text):
        """Generate SHA-256 hash"""
        return hashlib.sha256(text.encode()).hexdigest()
    
    @staticmethod
    def hash_sha512(text):
        """Generate SHA-512 hash"""
        return hashlib.sha512(text.encode()).hexdigest()
    
    @staticmethod
    def hash_hmac(text, secret_key):
        """Generate HMAC-SHA256"""
        return hmac.new(
            secret_key.encode(),
            text.encode(),
            hashlib.sha256
        ).hexdigest()
    
    # ============ PASSWORD HASHING ============
    @staticmethod
    def hash_password_bcrypt(password):
        """Hash password using bcrypt"""
        salt = bcrypt.gensalt(rounds=12)
        hashed = bcrypt.hashpw(password.encode(), salt)
        return hashed.decode()
    
    @staticmethod
    def verify_password_bcrypt(password, hashed):
        """Verify bcrypt password"""
        try:
            return bcrypt.checkpw(password.encode(), hashed.encode())
        except:
            return False
    
    @staticmethod
    def hash_password_argon2(password):
        """Hash password using Argon2"""
        ph = PasswordHasher()
        return ph.hash(password)
    
    @staticmethod
    def verify_password_argon2(password, hashed):
        """Verify Argon2 password"""
        try:
            ph = PasswordHasher()
            ph.verify(hashed, password)
            return True
        except VerifyMismatchError:
            return False
    
    # ============ ENCODING ============
    @staticmethod
    def base64_encode(text):
        """Encode text to base64"""
        return b64encode(text.encode()).decode()
    
    @staticmethod
    def base64_decode(text):
        """Decode base64 text"""
        try:
            return b64decode(text).decode()
        except:
            return "Decoding failed"
    
    @staticmethod
    def hex_encode(text):
        """Encode text to hexadecimal"""
        return text.encode().hex()
    
    @staticmethod
    def hex_decode(text):
        """Decode hexadecimal text"""
        try:
            return bytes.fromhex(text).decode()
        except:
            return "Decoding failed"
    
    # ============ DIGITAL SIGNATURES ============
    @staticmethod
    def sign_message(message, private_key_pem):
        """Create digital signature"""
        try:
            private_key = serialization.load_pem_private_key(
                private_key_pem.encode(),
                password=None,
                backend=default_backend()
            )
            
            signature = private_key.sign(
                message.encode(),
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            
            return b64encode(signature).decode()
        except Exception as e:
            return f"Signing failed: {str(e)}"
    
    @staticmethod
    def verify_signature(message, signature, public_key_pem):
        """Verify digital signature"""
        try:
            public_key = serialization.load_pem_public_key(
                public_key_pem.encode(),
                backend=default_backend()
            )
            
            signature_bytes = b64decode(signature)
            public_key.verify(
                signature_bytes,
                message.encode(),
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            
            return True
        except:
            return False
    
    # ============ PERFORMANCE METRICS ============
    @staticmethod
    def measure_encryption_time(plaintext, key, iterations=100):
        """Measure encryption performance"""
        start = time.time()
        for _ in range(iterations):
            CryptoAlgorithms.aes_encrypt(plaintext, key)
        end = time.time()
        
        return {
            'iterations': iterations,
            'total_time': end - start,
            'avg_time': (end - start) / iterations,
            'ops_per_second': iterations / (end - start)
        }

