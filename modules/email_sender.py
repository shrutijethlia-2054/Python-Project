import smtplib
import keyring
from modules.logger import log_event

def send_email(from_email, password, to_email, subject, body):
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)  
        server.starttls()                              
        server.login(from_email, password)            
        message = f"Subject: {subject}\n\n{body}"     
        server.sendmail(from_email, to_email, message) 
        server.quit()                                  
        log_event(f"{from_email} Email sent successfully! to {to_email}")                              
        return True, "Email sent successfully!"
    except Exception as e:
        log_event(f"Email failed - {from_email} to {to_email} - Error: {str(e)}")
        return False, str(e)
    
SERVICE = "myproject_email"
    
def save_default_password(email, password):
    """Save password to secure vault — call once from GUI"""
    keyring.set_password(SERVICE, email, password)
    log_event(f"Password saved securely for {email}")

def send_default(to_email, subject, body):
    """Sends from default email using saved password"""
    from_email = "shrutijethlia@gmail.com"
    
    # read from secure vault
    password = keyring.get_password(SERVICE, from_email)
    
    if not password:
        log_event("No password found in vault!")
        return False, "Please save your email password first!"
    
    return send_email(from_email, password, to_email, subject, body)































# run this ONCE in terminal
# python -c "import keyring; keyring.set_password('myproject_email', 'shrutijethlia@gmail.com', )"