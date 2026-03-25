from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import rsa
import base64
import os
import cv2
import numpy as np
from PIL import Image
import io
import json
from werkzeug.utils import secure_filename
import uuid

app = Flask(__name__)
CORS(app)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['STATIC_FOLDER'] = 'static'

os.makedirs('uploads', exist_ok=True)
os.makedirs('static', exist_ok=True)

current_keys = {
    'public_key': None,
    'private_key': None,
    'pub_key_data': None,
    'priv_key_data': None
}

def generate_rsa_keys():
    (public_key, private_key) = rsa.newkeys(2048)
    pub_key_pem = public_key.save_pkcs1()
    priv_key_pem = private_key.save_pkcs1()
    return {
        'public': public_key,
        'private': private_key,
        'public_pem': pub_key_pem,
        'private_pem': priv_key_pem
    }

def encrypt_message(message, public_key):
    try:
        message_bytes = message.encode('utf-8')
        encrypted = rsa.encrypt(message_bytes, public_key)
        encrypted_b64 = base64.b64encode(encrypted).decode('utf-8')
        return encrypted_b64
    except Exception as e:
        print(f"Encryption error: {e}")
        return None

def decrypt_message(encrypted_b64, private_key):
    try:
        encrypted = base64.b64decode(encrypted_b64)
        decrypted = rsa.decrypt(encrypted, private_key)
        return decrypted.decode('utf-8')
    except Exception as e:
        print(f"Decryption error: {e}")
        return None

def encode_message_in_image(image_path, message, output_path):
    """Fixed: Proper binary encoding"""
    try:
        img = cv2.imread(image_path)
        if img is None:
            return False, "Could not read image"
        
        # Convert message to bytes
        message_bytes = message.encode('utf-8')
        
        # Create data with length header (4 bytes for length)
        message_length = len(message_bytes)
        length_bytes = message_length.to_bytes(4, byteorder='big')
        data = length_bytes + message_bytes
        
        # Convert to binary string
        binary_data = ''.join(format(byte, '08b') for byte in data)
        
        # Add end marker
        binary_data += '1111111111111110'
        
        # Check capacity
        max_capacity = img.shape[0] * img.shape[1] * 3
        if len(binary_data) > max_capacity:
            return False, f"Message too long. Max capacity: {max_capacity//8} bytes"
        
        # Embed data
        idx = 0
        for i in range(img.shape[0]):
            for j in range(img.shape[1]):
                for k in range(3):
                    if idx < len(binary_data):
                        img[i][j][k] = (img[i][j][k] & 0xFE) | int(binary_data[idx])
                        idx += 1
                    else:
                        break
                if idx >= len(binary_data):
                    break
            if idx >= len(binary_data):
                break
        
        cv2.imwrite(output_path, img)
        return True, f"Message hidden successfully. Used {idx} bits."
        
    except Exception as e:
        return False, f"Error: {str(e)}"

def decode_message_from_image(image_path):
    """Fixed: Proper binary extraction"""
    try:
        img = cv2.imread(image_path)
        if img is None:
            return None, "Could not read image"
        
        # Extract LSBs
        binary_data = ""
        for i in range(img.shape[0]):
            for j in range(img.shape[1]):
                for k in range(3):
                    binary_data += str(img[i][j][k] & 1)
        
        # Extract length (first 32 bits)
        if len(binary_data) < 32:
            return None, "No hidden data found"
        
        length_bits = binary_data[:32]
        message_length = int(length_bits, 2)
        
        # Validate length
        if message_length <= 0 or message_length > 1000000:
            return None, "Invalid message length"
        
        # Extract message bits
        message_bits = binary_data[32:32 + (message_length * 8)]
        
        # Convert bits to bytes
        message_bytes = bytearray()
        for i in range(0, len(message_bits), 8):
            if i + 8 <= len(message_bits):
                byte_bits = message_bits[i:i+8]
                message_bytes.append(int(byte_bits, 2))
        
        # Decode to string
        try:
            message = message_bytes.decode('utf-8')
            return message, "Message extracted successfully"
        except UnicodeDecodeError:
            return None, "Failed to decode message - data corrupted"
        
    except Exception as e:
        return None, f"Error: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encode')
def encode_page():
    return render_template('encode.html')

@app.route('/decode')
def decode_page():
    return render_template('decode.html')

@app.route('/api/generate_keys', methods=['POST'])
def generate_keys():
    try:
        keys = generate_rsa_keys()
        return jsonify({
            'success': True,
            'public_key': keys['public_pem'].decode('utf-8'),
            'private_key': keys['private_pem'].decode('utf-8')
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/encode', methods=['POST'])
def encode():
    try:
        message = request.form.get('message')
        public_key_pem = request.form.get('public_key')
        image = request.files.get('image')
        
        if not message or not public_key_pem or not image:
            return jsonify({'success': False, 'error': 'Missing required fields'})
        
        # Load public key
        try:
            public_key = rsa.PublicKey.load_pkcs1(public_key_pem.encode('utf-8'))
        except:
            return jsonify({'success': False, 'error': 'Invalid public key'})
        
        # Encrypt message
        encrypted_message = encrypt_message(message, public_key)
        if not encrypted_message:
            return jsonify({'success': False, 'error': 'Encryption failed'})
        
        # Save image
        filename = f"{uuid.uuid4().hex}_{secure_filename(image.filename)}"
        input_path = os.path.join('uploads', filename)
        image.save(input_path)
        
        # Encode
        output_filename = f"stego_{filename}"
        output_path = os.path.join('static', output_filename)
        success, result = encode_message_in_image(input_path, encrypted_message, output_path)
        
        os.remove(input_path)
        
        if success:
            return jsonify({
                'success': True,
                'message': result,
                'stego_image': output_filename
            })
        else:
            return jsonify({'success': False, 'error': result})
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/decode', methods=['POST'])
def decode():
    try:
        private_key_pem = request.form.get('private_key')
        image = request.files.get('image')
        
        if not private_key_pem or not image:
            return jsonify({'success': False, 'error': 'Missing required fields'})
        
        # Load private key
        try:
            private_key = rsa.PrivateKey.load_pkcs1(private_key_pem.encode('utf-8'))
        except:
            return jsonify({'success': False, 'error': 'Invalid private key'})
        
        # Save image
        filename = f"{uuid.uuid4().hex}_{secure_filename(image.filename)}"
        input_path = os.path.join('uploads', filename)
        image.save(input_path)
        
        # Extract encrypted message
        encrypted_message, result = decode_message_from_image(input_path)
        
        os.remove(input_path)
        
        if not encrypted_message:
            return jsonify({'success': False, 'error': result})
        
        # Decrypt
        decrypted_message = decrypt_message(encrypted_message, private_key)
        
        if not decrypted_message:
            return jsonify({'success': False, 'error': 'Decryption failed - wrong private key?'})
        
        return jsonify({
            'success': True,
            'message': decrypted_message
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/download/<filename>')
def download(filename):
    try:
        filepath = os.path.join('static', filename)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        else:
            return jsonify({'success': False, 'error': 'File not found'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 STEGANOGRAPHY PROJECT STARTING")
    print("="*60)
    app.run(debug=True, host='0.0.0.0', port=5000)