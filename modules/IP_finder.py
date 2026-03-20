import socket
from modules.logger import log_event

def get_ip(domain):
    try:
        ip = socket.gethostbyname(domain)  
        log_event(f"IP found - {domain} → {ip}")                     
        return True, ip                    
    except socket.gaierror: #Get Address Info Error
        log_event(f"{domain} not found")                     
        return False, "Domain not found!" 