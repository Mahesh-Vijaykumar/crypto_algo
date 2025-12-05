import os
from werkzeug.utils import secure_filename

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'jpg', 'png', 'docx', 'bin'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file, upload_folder):
    """Save uploaded file securely"""
    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder)
    
    filename = secure_filename(file.filename)
    filepath = os.path.join(upload_folder, filename)
    file.save(filepath)
    return filepath

def format_output(data, data_type='text'):
    """Format output for display"""
    if data_type == 'hash':
        return {
            'value': data,
            'length': len(data),
            'display': data
        }
    elif data_type == 'encrypted':
        return {
            'value': data,
            'length': len(data),
            'preview': data[:100] + '...' if len(data) > 100 else data
        }
    else:
        return {'value': data}

def validate_input(text, min_length=1, max_length=10000):
    """Validate user input"""
    if not text:
        return False, "Input cannot be empty"
    if len(text) < min_length:
        return False, f"Input must be at least {min_length} characters"
    if len(text) > max_length:
        return False, f"Input cannot exceed {max_length} characters"
    return True, "Valid"

def get_algorithm_info():
    """Get information about all algorithms"""
    return {
        'caesar': {
            'name': 'Caesar Cipher',
            'type': 'Symmetric',
            'security': 'Very Low',
            'description': 'Simple substitution cipher with fixed shift'
        },
        'vigenere': {
            'name': 'Vigenère Cipher',
            'type': 'Symmetric',
            'security': 'Low',
            'description': 'Polyalphabetic substitution cipher'
        },
        'aes': {
            'name': 'Advanced Encryption Standard',
            'type': 'Symmetric',
            'security': 'Very High',
            'description': 'Modern symmetric encryption standard'
        },
        'rsa': {
            'name': 'RSA Encryption',
            'type': 'Asymmetric',
            'security': 'High',
            'description': 'Public-key cryptosystem'
        },
        'sha256': {
            'name': 'SHA-256',
            'type': 'Hash',
            'security': 'High',
            'description': 'Cryptographic hash function'
        },
        'bcrypt': {
            'name': 'bcrypt',
            'type': 'Password Hash',
            'security': 'Very High',
            'description': 'Secure password hashing'
        }
    }

