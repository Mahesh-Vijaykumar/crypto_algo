# 🔐 Cryptographic Algorithms Web Application

A comprehensive web application for learning and demonstrating cryptographic algorithms using Flask.

## Features

✅ **8+ Cryptographic Algorithms**
- Caesar Cipher (with brute force demo)
- Vigenère Cipher
- AES Encryption (CBC, ECB, CTR modes)
- RSA Encryption (with key generation)
- Hash Functions (MD5, SHA-256, SHA-512, HMAC)
- Password Hashing (bcrypt, Argon2)
- Digital Signatures
- Base64 & Hex Encoding
- File Encryption/Decryption

✅ **Modern Web Interface**
- Responsive design
- Real-time demonstrations
- Interactive UI
- Performance metrics

✅ **Security Best Practices**
- Input validation
- Secure key generation
- Proper error handling
- Educational warnings

## Quick Start

### 1. Setup Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Application

```bash
python app.py
```

### 3. Access Application

Open your browser and navigate to: **http://localhost:5000**

## Project Structure

```
crypto_app/
├── app.py                  # Main Flask application
├── config.py               # Configuration settings
├── crypto_utils.py         # All crypto implementations
├── utils.py                # Helper functions
├── requirements.txt         # Python dependencies
├── templates/              # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── caesar.html
│   ├── vigenere.html
│   ├── aes.html
│   ├── rsa.html
│   ├── hash.html
│   ├── password.html
│   ├── digital_signature.html
│   └── file_encryption.html
└── static/
    └── uploads/            # Encrypted files storage
```

## Usage Examples

### Caesar Cipher
- Plaintext: "HELLO"
- Shift: 3
- Result: "KHOOR"

### Vigenère Cipher
- Plaintext: "HELLO"
- Key: "KEY"
- Result: Encrypted text

### AES Encryption
- Use a key of 16+ characters
- Supports CBC, ECB, and CTR modes
- CBC mode is recommended

### RSA Encryption
1. Generate key pair first
2. Use public key to encrypt
3. Use private key to decrypt

### Password Hashing
- bcrypt: Industry standard
- Argon2: Winner of Password Hashing Competition
- Both are secure for production use

## API Endpoints

### Caesar Cipher
- `POST /api/caesar/encrypt` - Encrypt text
- `POST /api/caesar/decrypt` - Decrypt text
- `POST /api/caesar/bruteforce` - Brute force attack

### Vigenère Cipher
- `POST /api/vigenere/encrypt` - Encrypt text
- `POST /api/vigenere/decrypt` - Decrypt text

### AES
- `POST /api/aes/encrypt` - Encrypt text
- `POST /api/aes/decrypt` - Decrypt text

### RSA
- `POST /api/rsa/generate-keys` - Generate key pair
- `POST /api/rsa/encrypt` - Encrypt text
- `POST /api/rsa/decrypt` - Decrypt text

### Hashing
- `POST /api/hash/md5` - MD5 hash
- `POST /api/hash/sha256` - SHA-256 hash
- `POST /api/hash/sha512` - SHA-512 hash
- `POST /api/hash/hmac` - HMAC-SHA256

### Password Hashing
- `POST /api/password/bcrypt/hash` - Hash password
- `POST /api/password/bcrypt/verify` - Verify password
- `POST /api/password/argon2/hash` - Hash password
- `POST /api/password/argon2/verify` - Verify password

### Digital Signatures
- `POST /api/signature/sign` - Sign message
- `POST /api/signature/verify` - Verify signature

### File Operations
- `POST /api/file/encrypt` - Encrypt file
- `POST /api/file/decrypt` - Decrypt file
- `GET /api/file/download/<filename>` - Download file

## Security Notes

⚠️ **Important Warnings:**
- MD5 is cryptographically broken - for demonstration only
- Caesar and Vigenère ciphers are insecure - educational purposes only
- Never use weak algorithms in production
- Always use strong, randomly generated keys
- Keep private keys secure and never share them

## Requirements

- Python 3.8+
- Flask 2.3.3
- cryptography 41.0.0
- bcrypt 4.1.1
- argon2-cffi 23.1.0

## Development

For development, the app runs in debug mode. For production:

1. Set `DEBUG = False` in `config.py`
2. Use a strong `SECRET_KEY` (set via environment variable)
3. Use a production WSGI server (e.g., Gunicorn)

## 🚀 Free Deployment

This app is ready for free deployment on platforms like **Render**, **Railway**, or **Vercel**.

### Quick Deploy to Render (Recommended)

1. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/crypto_app.git
   git push -u origin main
   ```

2. **Deploy on Render**:
   - Go to [render.com](https://render.com) and sign up
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
   - Plan: **Free**
   - Click "Create Web Service"

3. **Your app will be live!** 🎉

For detailed deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md)

## License

Educational project for learning cryptographic algorithms.

## Contributing

This is an educational project. Feel free to extend it with additional algorithms or features!

