import itertools
import hashlib
import string
from modules.logger import log_event

# ── Charset options user can choose ────────
CHARSETS = {
    "Only Numbers"           : string.digits,
    "Only Letters"           : string.ascii_letters,
    "Letters + Numbers"      : string.ascii_letters + string.digits,
    "Letters + Numbers + Symbols" : string.ascii_letters + string.digits + string.punctuation
}


running = False

def hash_password(password):
    
    return hashlib.sha256(password.encode()).hexdigest()

def brute_force(target_hash, max_length, charset_choice, callback):
    
    global running
    running = True

    charset = CHARSETS[charset_choice]
    attempts = 0

    log_event(f"Brute force started - charset: {charset_choice} - max length: {max_length}")


    for length in range(1, max_length + 1):
        for guess in itertools.product(charset, repeat=length):
            if not running:
                log_event(f"Brute force stopped by user - attempts: {attempts}")
                callback(f"Stopped after {attempts} attempts", None)
                return

            attempts += 1
            guess_str = ''.join(guess)

            # update GUI every 50000 attempts
            if attempts % 50000 == 0:
                callback(f"Trying: {guess_str} | Attempts: {attempts}", None)

            # check if guess matches
            if hashlib.sha256(guess_str.encode()).hexdigest() == target_hash:
                log_event(f"Password cracked! → {guess_str} in {attempts} attempts")
                callback(f"Password found: {guess_str} in {attempts} attempts", guess_str)
                running = False
                return

    log_event(f"Brute force failed - attempts: {attempts}")
    callback(f"Password not found after {attempts} attempts", None)
    running = False

def stop_brute_force():
    global running
    running = False
    log_event("Brute force stopped by user")


