import dns.resolver  # pyright: ignore[reportMissingImports]
from modules.logger import log_event

def sub_domain(domain, wordlist="subdomain.txt", callback=None):
    if not domain:
        return False, "Domain cannot be empty!"

    try:
        with open(wordlist, "r") as file:  
            subs = file.read().splitlines()
    except FileNotFoundError:
        log_event(f"{wordlist} not found!")
        return False, f"{wordlist} file not found!"

    found = []   # collect all found subdomains
    log_event(f"Subdomain scan started - {domain}")

    for sub in subs:
        full_domain = f"{sub}.{domain}"
        try:
            dns.resolver.resolve(full_domain, "A")
            log_event(f"Subdomain found: {full_domain}")
            found.append(full_domain)

            # update GUI in real time if callback provided
            if callback:
                callback(f"[+] Found: {full_domain}", found)

        except dns.resolver.NXDOMAIN:
            log_event(f"Subdomain not found: {full_domain}")

        except dns.resolver.NoAnswer:
            log_event(f"No IP for subdomain: {full_domain}")

        except Exception as e:
            log_event(f"Error checking {full_domain}: {str(e)}")

    log_event(f"Scan complete - {len(found)} subdomains found for {domain}")
    return True, found

