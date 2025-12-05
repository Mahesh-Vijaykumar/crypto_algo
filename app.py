from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
from config import config
from crypto_utils import CryptoAlgorithms
from utils import validate_input, format_output, get_algorithm_info, allowed_file, save_uploaded_file

# Initialize Flask app
app = Flask(__name__)

# Use production config if PORT environment variable is set (deployment)
# Otherwise use development config
env = os.getenv('FLASK_ENV', 'development')
if env == 'production' or os.getenv('PORT'):
    app.config.from_object(config['production'])
else:
    app.config.from_object(config['development'])

CORS(app)

# Create upload folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ============ HOME ROUTE ============
@app.route('/')
def index():
    """Home page"""
    algorithms = get_algorithm_info()
    return render_template('index.html', algorithms=algorithms)

# ============ CAESAR CIPHER ROUTES ============
@app.route('/caesar', methods=['GET'])
def caesar_page():
    """Caesar cipher page"""
    return render_template('caesar.html')

@app.route('/api/caesar/encrypt', methods=['POST'])
def caesar_encrypt():
    """Encrypt with Caesar cipher"""
    data = request.get_json()
    plaintext = data.get('text', '')
    shift = int(data.get('shift', 3))
    
    valid, msg = validate_input(plaintext)
    if not valid:
        return jsonify({'error': msg}), 400
    
    ciphertext = CryptoAlgorithms.caesar_encrypt(plaintext, shift)
    return jsonify({
        'success': True,
        'plaintext': plaintext,
        'ciphertext': ciphertext,
        'shift': shift
    })

@app.route('/api/caesar/decrypt', methods=['POST'])
def caesar_decrypt():
    """Decrypt Caesar cipher"""
    data = request.get_json()
    ciphertext = data.get('text', '')
    shift = int(data.get('shift', 3))
    
    plaintext = CryptoAlgorithms.caesar_decrypt(ciphertext, shift)
    return jsonify({
        'success': True,
        'ciphertext': ciphertext,
        'plaintext': plaintext,
        'shift': shift
    })

@app.route('/api/caesar/bruteforce', methods=['POST'])
def caesar_bruteforce():
    """Brute force Caesar cipher"""
    data = request.get_json()
    ciphertext = data.get('text', '')
    
    results = CryptoAlgorithms.caesar_brute_force(ciphertext)
    return jsonify({
        'success': True,
        'results': results,
        'total_shifts': 26
    })

# ============ VIGENÈRE CIPHER ROUTES ============
@app.route('/vigenere', methods=['GET'])
def vigenere_page():
    """Vigenère cipher page"""
    return render_template('vigenere.html')

@app.route('/api/vigenere/encrypt', methods=['POST'])
def vigenere_encrypt():
    """Encrypt with Vigenère cipher"""
    data = request.get_json()
    plaintext = data.get('text', '')
    key = data.get('key', '')
    
    valid, msg = validate_input(plaintext)
    if not valid:
        return jsonify({'error': msg}), 400
    if not key:
        return jsonify({'error': 'Key required'}), 400
    
    ciphertext = CryptoAlgorithms.vigenere_encrypt(plaintext, key)
    return jsonify({
        'success': True,
        'plaintext': plaintext,
        'ciphertext': ciphertext,
        'key': key
    })

@app.route('/api/vigenere/decrypt', methods=['POST'])
def vigenere_decrypt():
    """Decrypt Vigenère cipher"""
    data = request.get_json()
    ciphertext = data.get('text', '')
    key = data.get('key', '')
    
    plaintext = CryptoAlgorithms.vigenere_decrypt(ciphertext, key)
    return jsonify({
        'success': True,
        'ciphertext': ciphertext,
        'plaintext': plaintext,
        'key': key
    })

# ============ AES ENCRYPTION ROUTES ============
@app.route('/aes', methods=['GET'])
def aes_page():
    """AES encryption page"""
    return render_template('aes.html')

@app.route('/api/aes/encrypt', methods=['POST'])
def aes_encrypt():
    """Encrypt with AES"""
    data = request.get_json()
    plaintext = data.get('text', '')
    key = data.get('key', '')
    mode = data.get('mode', 'CBC')
    
    valid, msg = validate_input(plaintext)
    if not valid:
        return jsonify({'error': msg}), 400
    if not key:
        return jsonify({'error': 'Key required'}), 400
    
    ciphertext = CryptoAlgorithms.aes_encrypt(plaintext, key, mode)
    return jsonify({
        'success': True,
        'plaintext': plaintext,
        'ciphertext': ciphertext,
        'key_length': len(key),
        'mode': mode
    })

@app.route('/api/aes/decrypt', methods=['POST'])
def aes_decrypt():
    """Decrypt AES"""
    data = request.get_json()
    ciphertext = data.get('text', '')
    key = data.get('key', '')
    mode = data.get('mode', 'CBC')
    
    plaintext = CryptoAlgorithms.aes_decrypt(ciphertext, key, mode)
    return jsonify({
        'success': True,
        'ciphertext': ciphertext,
        'plaintext': plaintext,
        'mode': mode
    })

# ============ RSA ENCRYPTION ROUTES ============
@app.route('/rsa', methods=['GET'])
def rsa_page():
    """RSA encryption page"""
    return render_template('rsa.html')

@app.route('/api/rsa/generate-keys', methods=['POST'])
def rsa_generate_keys():
    """Generate RSA key pair"""
    data = request.get_json()
    key_size = int(data.get('key_size', 2048))
    
    keys = CryptoAlgorithms.rsa_generate_keys(key_size)
    return jsonify({
        'success': True,
        'public_key': keys['public_key'],
        'private_key': keys['private_key'],
        'key_size': key_size
    })

@app.route('/api/rsa/encrypt', methods=['POST'])
def rsa_encrypt():
    """Encrypt with RSA"""
    data = request.get_json()
    plaintext = data.get('text', '')
    public_key = data.get('public_key', '')
    
    ciphertext = CryptoAlgorithms.rsa_encrypt(plaintext, public_key)
    return jsonify({
        'success': True,
        'plaintext': plaintext,
        'ciphertext': ciphertext
    })

@app.route('/api/rsa/decrypt', methods=['POST'])
def rsa_decrypt():
    """Decrypt with RSA"""
    data = request.get_json()
    ciphertext = data.get('text', '')
    private_key = data.get('private_key', '')
    
    plaintext = CryptoAlgorithms.rsa_decrypt(ciphertext, private_key)
    return jsonify({
        'success': True,
        'ciphertext': ciphertext,
        'plaintext': plaintext
    })

# ============ HASHING ROUTES ============
@app.route('/hash', methods=['GET'])
def hash_page():
    """Hashing page"""
    return render_template('hash.html')

@app.route('/api/hash/md5', methods=['POST'])
def hash_md5():
    """Generate MD5 hash"""
    data = request.get_json()
    text = data.get('text', '')
    
    hash_value = CryptoAlgorithms.hash_md5(text)
    return jsonify({
        'success': True,
        'text': text,
        'hash': hash_value,
        'algorithm': 'MD5',
        'warning': 'MD5 is cryptographically broken - for demonstration only'
    })

@app.route('/api/hash/sha256', methods=['POST'])
def hash_sha256():
    """Generate SHA-256 hash"""
    data = request.get_json()
    text = data.get('text', '')
    
    hash_value = CryptoAlgorithms.hash_sha256(text)
    return jsonify({
        'success': True,
        'text': text,
        'hash': hash_value,
        'algorithm': 'SHA-256'
    })

@app.route('/api/hash/sha512', methods=['POST'])
def hash_sha512():
    """Generate SHA-512 hash"""
    data = request.get_json()
    text = data.get('text', '')
    
    hash_value = CryptoAlgorithms.hash_sha512(text)
    return jsonify({
        'success': True,
        'text': text,
        'hash': hash_value,
        'algorithm': 'SHA-512'
    })

@app.route('/api/hash/hmac', methods=['POST'])
def hash_hmac():
    """Generate HMAC"""
    data = request.get_json()
    text = data.get('text', '')
    secret = data.get('secret', '')
    
    hmac_value = CryptoAlgorithms.hash_hmac(text, secret)
    return jsonify({
        'success': True,
        'text': text,
        'secret': secret,
        'hmac': hmac_value,
        'algorithm': 'HMAC-SHA256'
    })

# ============ PASSWORD HASHING ROUTES ============
@app.route('/password', methods=['GET'])
def password_page():
    """Password hashing page"""
    return render_template('password.html')

@app.route('/api/password/bcrypt/hash', methods=['POST'])
def password_bcrypt_hash():
    """Hash password with bcrypt"""
    data = request.get_json()
    password = data.get('password', '')
    
    if len(password) < 6:
        return jsonify({'error': 'Password too short'}), 400
    
    hashed = CryptoAlgorithms.hash_password_bcrypt(password)
    return jsonify({
        'success': True,
        'password': password,
        'hashed': hashed,
        'algorithm': 'bcrypt'
    })

@app.route('/api/password/bcrypt/verify', methods=['POST'])
def password_bcrypt_verify():
    """Verify bcrypt password"""
    data = request.get_json()
    password = data.get('password', '')
    hashed = data.get('hashed', '')
    
    verified = CryptoAlgorithms.verify_password_bcrypt(password, hashed)
    return jsonify({
        'success': True,
        'password': password,
        'hashed': hashed,
        'verified': verified,
        'algorithm': 'bcrypt'
    })

@app.route('/api/password/argon2/hash', methods=['POST'])
def password_argon2_hash():
    """Hash password with Argon2"""
    data = request.get_json()
    password = data.get('password', '')
    
    if len(password) < 6:
        return jsonify({'error': 'Password too short'}), 400
    
    hashed = CryptoAlgorithms.hash_password_argon2(password)
    return jsonify({
        'success': True,
        'password': password,
        'hashed': hashed,
        'algorithm': 'Argon2'
    })

@app.route('/api/password/argon2/verify', methods=['POST'])
def password_argon2_verify():
    """Verify Argon2 password"""
    data = request.get_json()
    password = data.get('password', '')
    hashed = data.get('hashed', '')
    
    verified = CryptoAlgorithms.verify_password_argon2(password, hashed)
    return jsonify({
        'success': True,
        'password': password,
        'hashed': hashed,
        'verified': verified,
        'algorithm': 'Argon2'
    })

# ============ ENCODING ROUTES ============
@app.route('/api/encode/base64', methods=['POST'])
def encode_base64():
    """Encode to Base64"""
    data = request.get_json()
    text = data.get('text', '')
    
    encoded = CryptoAlgorithms.base64_encode(text)
    return jsonify({
        'success': True,
        'original': text,
        'encoded': encoded,
        'type': 'Base64'
    })

@app.route('/api/decode/base64', methods=['POST'])
def decode_base64():
    """Decode Base64"""
    data = request.get_json()
    text = data.get('text', '')
    
    decoded = CryptoAlgorithms.base64_decode(text)
    return jsonify({
        'success': True,
        'encoded': text,
        'decoded': decoded,
        'type': 'Base64'
    })

@app.route('/api/encode/hex', methods=['POST'])
def encode_hex():
    """Encode to Hexadecimal"""
    data = request.get_json()
    text = data.get('text', '')
    
    encoded = CryptoAlgorithms.hex_encode(text)
    return jsonify({
        'success': True,
        'original': text,
        'encoded': encoded,
        'type': 'Hexadecimal'
    })

@app.route('/api/decode/hex', methods=['POST'])
def decode_hex():
    """Decode Hexadecimal"""
    data = request.get_json()
    text = data.get('text', '')
    
    decoded = CryptoAlgorithms.hex_decode(text)
    return jsonify({
        'success': True,
        'encoded': text,
        'decoded': decoded,
        'type': 'Hexadecimal'
    })

# ============ DIGITAL SIGNATURE ROUTES ============
@app.route('/signature', methods=['GET'])
def signature_page():
    """Digital signature page"""
    return render_template('digital_signature.html')

@app.route('/api/signature/sign', methods=['POST'])
def sign_message():
    """Create digital signature"""
    data = request.get_json()
    message = data.get('message', '')
    private_key = data.get('private_key', '')
    
    signature = CryptoAlgorithms.sign_message(message, private_key)
    return jsonify({
        'success': True,
        'message': message,
        'signature': signature
    })

@app.route('/api/signature/verify', methods=['POST'])
def verify_message():
    """Verify digital signature"""
    data = request.get_json()
    message = data.get('message', '')
    signature = data.get('signature', '')
    public_key = data.get('public_key', '')
    
    verified = CryptoAlgorithms.verify_signature(message, signature, public_key)
    return jsonify({
        'success': True,
        'message': message,
        'signature': signature,
        'verified': verified
    })

# ============ FILE ENCRYPTION ROUTES ============
@app.route('/file-encryption', methods=['GET'])
def file_encryption_page():
    """File encryption page"""
    return render_template('file_encryption.html')

@app.route('/api/file/encrypt', methods=['POST'])
def file_encrypt():
    """Encrypt uploaded file"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    key = request.form.get('key', '')
    mode = request.form.get('mode', 'CBC')
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed'}), 400
    
    if not key:
        return jsonify({'error': 'Key required'}), 400
    
    try:
        # Read file content
        file_content = file.read()
        file_text = file_content.decode('utf-8', errors='ignore')
        
        # Encrypt
        encrypted = CryptoAlgorithms.aes_encrypt(file_text, key, mode)
        
        # Save encrypted file
        encrypted_filename = f"encrypted_{file.filename}"
        encrypted_path = os.path.join(app.config['UPLOAD_FOLDER'], encrypted_filename)
        with open(encrypted_path, 'w') as f:
            f.write(encrypted)
        
        return jsonify({
            'success': True,
            'filename': encrypted_filename,
            'download_url': f'/api/file/download/{encrypted_filename}'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/file/decrypt', methods=['POST'])
def file_decrypt():
    """Decrypt uploaded file"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    key = request.form.get('key', '')
    mode = request.form.get('mode', 'CBC')
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not key:
        return jsonify({'error': 'Key required'}), 400
    
    try:
        # Read encrypted content
        encrypted_content = file.read().decode('utf-8')
        
        # Decrypt
        decrypted = CryptoAlgorithms.aes_decrypt(encrypted_content, key, mode)
        
        # Save decrypted file
        decrypted_filename = f"decrypted_{file.filename.replace('encrypted_', '')}"
        decrypted_path = os.path.join(app.config['UPLOAD_FOLDER'], decrypted_filename)
        with open(decrypted_path, 'w') as f:
            f.write(decrypted)
        
        return jsonify({
            'success': True,
            'filename': decrypted_filename,
            'download_url': f'/api/file/download/{decrypted_filename}',
            'preview': decrypted[:200] + '...' if len(decrypted) > 200 else decrypted
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/file/download/<filename>', methods=['GET'])
def download_file(filename):
    """Download encrypted/decrypted file"""
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    return jsonify({'error': 'File not found'}), 404

# ============ ERROR HANDLERS ============
@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Bad request'}), 400

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

# ============ HEALTH CHECK ============
@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Cryptographic Algorithms Web Application'
    })

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV') != 'production'
    app.run(debug=debug, host='0.0.0.0', port=port)

