from flask import Flask, request, make_response, render_template
import base64
import hashlib
import secrets  
import os
app = Flask(__name__)
FLAG = 'ShrestaFF2{T1meTr4vel_Ch33wyCh1p}'
def validate_cookie(cookie: str) -> str:
    """Validate the cookie structure and contents, returning appropriate message."""
    if not cookie:
        return "No time travel credentials found."
    
    # Check for required pipe separator
    if '|' not in cookie:
        return "Invalid time-travel format. Missing temporal separator. Have you tried using a pipe?"
    
    try:
        encoded_value, provided_hash = cookie.split('|', 1)
    except ValueError:
        return "Temporal credentials corrupted. Failed to parse time signature."
    
    # Validate hash structure
    if len(provided_hash) != 64:  # SHA-256 hexdigest length
        return "Security hash mismatch. Invalid temporal signature length."
    
    try:
        expected_hash = hashlib.sha256(encoded_value.encode()).hexdigest()
    except Exception as e:
        return "Temporal security system failure. Could not verify credentials."
    
    # Validate hash match
    if not secrets.compare_digest(provided_hash, expected_hash):
        return "Security hash mismatch. Credentials tampering detected!"
    
    # Validate Base64 decoding
    try:
        decoded = base64.b64decode(encoded_value).decode()
    except (base64.binascii.Error, UnicodeDecodeError):
        return "Temporal credentials corrupted. Invalid encoding format."
    
    # Check for required year
    if "year=3023" not in decoded:
        return "Invalid temporal coordinates. Target year mismatch."
    
    return FLAG
@app.route('/')
def index():
    """Serve main page with initial cookie setup."""
    initial_data = b"year=2024|role=tourist"
    encoded_value = base64.b64encode(initial_data).decode()
    security_hash = hashlib.sha256(encoded_value.encode()).hexdigest()
    
    response = make_response(render_template('index.html'))
    response.set_cookie(
        'future_baker',
        f"{encoded_value}|{security_hash}",
        httponly=False,  
        secure=False,
        samesite='Lax'
    )
    return response
@app.route('/vault')
def vault():
    """Handle vault access attempts."""
    cookie = request.cookies.get('future_baker', '')
    message = validate_cookie(cookie)
    return render_template('vault.html', message=message)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)), debug=False)
