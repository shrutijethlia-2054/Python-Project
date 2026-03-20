import string
from modules.logger import log_event

def check_strength(password):
    if not password:
        return False, "Password cannot be empty!"

    has_upper  = any(c in string.ascii_uppercase for c in password)
    has_lower  = any(c in string.ascii_lowercase for c in password)
    has_digit  = any(c in string.digits for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    has_length = len(password) >= 8

    # check each requirement separately
    if not has_length:
        log_event(f"Weak password - too short")
        return False, "Password must be at least 8 characters!"
    if not has_upper:
        log_event(f"Weak password - no uppercase")
        return False, "Password must contain at least one uppercase letter!"
    if not has_lower:
        log_event(f"Weak password - no lowercase")
        return False, "Password must contain at least one lowercase letter!"
    if not has_digit:
        log_event(f"Weak password - no number")
        return False, "Password must contain at least one number!"
    if not has_symbol:
        log_event(f"Weak password - no symbol")
        return False, "Password must contain at least one symbol!"

    log_event("Strong password entered")
    return True, "[+]Password is strong!"


def get_score(password):
    score = 0

    if len(password) >= 8:                                    
        score += 1
    if any(c in string.ascii_uppercase for c in password):   
        score += 1
    if any(c in string.ascii_lowercase for c in password):    
        score += 1
    if any(c in string.digits for c in password):             
        score += 1
    if any(c in string.punctuation for c in password):        
        score += 1

    # score label
    labels = {
        0 : "Very Weak",
        1 : "Weak",
        2 : "Fair",
        3 : "Moderate",
        4 : "Strong",
        5 : "Very Strong"
    }

    return score, labels[score]