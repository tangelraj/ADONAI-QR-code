from flask import Flask, render_template, request, redirect, flash, jsonify, Response
import sqlite3
import os
import random
import string
from datetime import datetime, timedelta
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from urllib.parse import unquote

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
app.secret_key = 'adonai-secret-key'

# Gmail configuration for sending OTP
GMAIL_EMAIL = os.getenv('GMAIL_EMAIL', 'adonaielevators@gmail.com')
# Remove any spaces from app-password (Google may display it with spaces)
_raw_password = os.getenv('GMAIL_PASSWORD', '')
GMAIL_PASSWORD = _raw_password.replace(' ', '')
print(f"DEBUG - GMAIL_EMAIL loaded: {GMAIL_EMAIL}")
print(f"DEBUG - GMAIL_PASSWORD set: {'✓' if GMAIL_PASSWORD else '✗'}")

# Store OTPs temporarily (in production, use Redis or database)
otp_storage = {}

# WHITELIST: Only these approved phone numbers can submit the contact form
# Edit this list to add/remove authorized numbers
APPROVED_NUMBERS = [
    '7760502630',  # Company number
    '8792694177',  # Add your approved numbers here
    # Add more numbers as needed
]

# Ensure database exists
def init_db():
    with sqlite3.connect("database.db") as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT,
                verified INTEGER DEFAULT 0,
                submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()

def generate_otp():
    """Generate a 6-digit OTP"""
    return ''.join(random.choices(string.digits, k=6))

def send_otp_via_email(email, otp, name):
    """
    Send OTP to email via Gmail SMTP
    """
    try:
        print(f"\n{'='*60}")
        print(f"Attempting to send OTP via Email...")
        print(f"To: {email}")
        print(f"OTP: {otp}")
        print(f"{'='*60}\n")
        
        # Create email message
        msg = MIMEMultipart()
        msg['From'] = GMAIL_EMAIL
        msg['To'] = email
        msg['Subject'] = 'ADONAI ELEVATORS - OTP Verification'
        
        # Email body
        body = f"""
        <html>
            <body style="font-family: Arial, sans-serif;">
                <h2>ADONAI ELEVATORS</h2>
                <p>Hello {name},</p>
                <p>Your OTP for contact verification is:</p>
                <h1 style="color: #0066cc; text-align: center; letter-spacing: 5px;">{otp}</h1>
                <p>This code is valid for <strong>10 minutes</strong>.</p>
                <p>If you didn't request this, please ignore this email.</p>
                <hr>
                <p><small>© ADONAI ELEVATORS - All rights reserved</small></p>
            </body>
        </html>
        """
        
        msg.attach(MIMEText(body, 'html'))
        
        # Send via Gmail SMTP
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(GMAIL_EMAIL, GMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        print(f"\n{'='*60}")
        print(f"✅ OTP EMAIL SENT SUCCESSFULLY")
        print(f"To: {email}")
        print(f"{'='*60}\n")
        
        return True, None
    
    except Exception as e:
        error_msg = str(e)
        print(f"\n{'='*60}")
        print(f"❌ ERROR SENDING EMAIL OTP")
        print(f"Error: {error_msg}")
        print(f"{'='*60}\n")
        return False, error_msg

@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

@app.route('/submit-contact', methods=['POST'])
def submit_contact():
    """Handle contact form submission and generate OTP"""
    try:
        name = request.form.get('name', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()

        # Validate required fields
        if not name or not phone or not email:
            return jsonify({'success': False, 'message': 'Name, Phone, and Email are required.'})
        
        if len(phone) != 10 or not phone.isdigit():
            return jsonify({'success': False, 'message': 'Invalid phone number. Please enter 10 digits.'})
        
        if '@' not in email:
            return jsonify({'success': False, 'message': 'Invalid email address.'})
        
        # SECURITY: Check if phone number is whitelisted
        if phone not in APPROVED_NUMBERS:
            return jsonify({'success': False, 'message': 'This phone number is not authorized to submit. Please contact us directly.'})

        # Generate OTP
        otp = generate_otp()
        
        # Store OTP with expiry (valid for 10 minutes)
        otp_storage[phone] = {
            'otp': otp,
            'name': name,
            'phone': phone,
            'email': email,
            'message': message,
            'expires_at': datetime.now() + timedelta(minutes=10)
        }
        
        # Send OTP via Email
        sent, send_error = send_otp_via_email(email, otp, name)
        if sent:
            return jsonify({'success': True, 'message': f'OTP sent to {email}'})
        else:
            # Return error message from SMTP to help debugging (safe for local testing)
            return jsonify({'success': False, 'message': f'Failed to send OTP. {send_error}'}), 200
    
    except Exception as e:
        print(f"Error in submit_contact: {e}")
        return jsonify({'success': False, 'message': 'An error occurred. Please try again.'})

@app.route('/verify-otp', methods=['POST'])
def verify_otp():
    """Verify OTP and save contact to database"""
    try:
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        otp = request.form.get('otp', '').strip()

        # Check if OTP exists
        if phone not in otp_storage:
            flash("Invalid request. Please try again.")
            return redirect('/')
        
        otp_data = otp_storage[phone]
        
        # Check if OTP expired
        if datetime.now() > otp_data['expires_at']:
            del otp_storage[phone]
            flash("OTP expired. Please try again.")
            return redirect('/')
        
        # Check if OTP matches
        if otp != otp_data['otp']:
            flash("Invalid OTP. Please try again.")
            return redirect('/')
        
        # OTP verified - Save to database
        with sqlite3.connect("database.db") as conn:
            conn.execute(
                "INSERT INTO contacts (name, phone, email, message, verified) VALUES (?, ?, ?, ?, ?)",
                (otp_data['name'], otp_data['phone'], otp_data['email'], otp_data['message'], 1)
            )
            conn.commit()
        
        # Clean up OTP storage
        del otp_storage[phone]
        
        print(f"\n✅ Contact verified and saved: {otp_data['name']} ({phone})\n")
        flash("Thank you! Your details have been submitted successfully.")
        return redirect('/')
    
    except Exception as e:
        print(f"Error in verify_otp: {e}")
        flash("An error occurred. Please try again.")
        return redirect('/')

@app.route('/admin/whitelist', methods=['GET', 'POST'])
def manage_whitelist():
    """Admin panel to manage approved phone numbers"""
    if request.method == 'POST':
        admin_password = request.form.get('password', '')
        # Basic auth - in production use proper authentication with tokens
        if admin_password != os.getenv('ADMIN_PASSWORD', 'admin123'):
            return jsonify({'error': 'Invalid password'}), 401
        
        action = request.form.get('action')
        phone = request.form.get('phone', '').strip()
        
        if action == 'add' and phone and len(phone) == 10 and phone.isdigit():
            if phone not in APPROVED_NUMBERS:
                APPROVED_NUMBERS.append(phone)
                print(f"\n✅ Added {phone} to whitelist\n")
                return jsonify({'success': True, 'message': f'Phone {phone} added to whitelist'})
            return jsonify({'success': False, 'message': 'Phone already in whitelist'})
        
        elif action == 'remove' and phone in APPROVED_NUMBERS:
            APPROVED_NUMBERS.remove(phone)
            print(f"\n⛔ Removed {phone} from whitelist\n")
            return jsonify({'success': True, 'message': f'Phone {phone} removed from whitelist'})
        
        return jsonify({'success': False, 'message': 'Invalid request'}), 400
    
    # GET: return current whitelist
    return jsonify({'whitelisted_numbers': APPROVED_NUMBERS})

@app.route('/contacts', methods=['GET'])
def get_contacts():
    """API endpoint to view all contacts (for testing)"""
    try:
        with sqlite3.connect("database.db") as conn:
            conn.row_factory = sqlite3.Row
            contacts = conn.execute("SELECT * FROM contacts ORDER BY submitted_at DESC").fetchall()
            return jsonify([dict(row) for row in contacts])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/contact-info')
def contact_info():
    """Display company contact information"""
    company_info = {
        'name': 'ADONAI ELEVATORS',
        'md_name': 'Sunil Raj',
        'mobile': '7760502630',
        'email': 'adonaielevators@gmail.com',
        'address': '7th main, 1st cross, near SRS building, Abbigerre, Kammagondanahalli, Jallahalli, Bangalore, Karnataka-560015'
    }
    return render_template('contact_info.html', company=company_info)

@app.route('/download-vcard')
def download_vcard():
    """Download company details as vCard (.vcf) file - Works Worldwide"""
    try:
        # Get parameters from URL
        name = unquote(request.args.get('name', 'ADONAI ELEVATORS'))
        phone = unquote(request.args.get('phone', ''))
        email = unquote(request.args.get('email', ''))
        address = unquote(request.args.get('address', ''))
        md = unquote(request.args.get('md', ''))
        
        # Create vCard content (vCard 3.0 format)
        vcard = f"""BEGIN:VCARD
VERSION:3.0
FN:{name}
ORG:{name}
TITLE:Managing Director
N:{md};;;
TEL;TYPE=CELL:{phone}
EMAIL:{email}
ADR;TYPE=WORK:;;{address}
URL:http://localhost:5000/contact-info
NOTE:Digital Visiting Card - Worldwide
END:VCARD"""
        
        # Return as downloadable file
        return Response(
            vcard,
            mimetype='text/vcard',
            headers={
                'Content-Disposition': 'attachment; filename="ADONAI_ELEVATORS.vcf"'
            }
        )
    except Exception as e:
        print(f"Error generating vCard: {e}")
        return jsonify({'error': 'Failed to generate vCard'}), 500

if __name__ == '__main__':
    init_db()
    # Use PORT environment variable for cloud deployment (Render, Heroku, etc)
    # Falls back to 5000 for local development
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
