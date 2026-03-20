import requests
from modules.logger import log_event

SQL_ERRORS = [
   "sql", "mysql", "sqlite", "postgresql", "oracle",
    "syntax error", "sql error", "database error",
    "unclosed quotation", "unknown column",
    "you have an error in your sql syntax",
    "warning: mysql", "invalid query",
    "quoted string not properly terminated",
    "supplied argument is not a valid mysql",
    "error in your sql syntax",
    "mysql_fetch",
    "num_rows",
    "unexpected end of sql command",
]

TEST_VALUES = ["'", "\"", "\"\"", ";", "1=1", "' OR '1'='1"]

def test_input(url, param, test_value):
    try:
        payload  = {param: test_value}
        response = requests.get(url, params=payload, timeout=5)
        text     = response.text.lower()

        for error in SQL_ERRORS:
            if error in text:
                log_event(f"SQL error detected - url: {url} param: {param} value: {test_value}")
                return True

    except requests.exceptions.RequestException as e:
        log_event(f"Request failed - {str(e)}")

    return False

def scan(url, param, callback=None):
    if not url or not param:
        return False, "URL and parameter are required!"

    log_event(f"SQL scan started - url: {url} param: {param}")

    for value in TEST_VALUES:
        if callback:
            callback(f"Trying: {value}", None)

        if test_input(url, param, value):
            log_event(f"[+] Vulnerability found with: {value}")
            if callback:
                callback(f"[-] SQL Error found with: {value}")
            return True, f"Vulnerable! Input: {value}"  

        else:
            if callback:
                callback(f"[+] Safe with: {value}", None)

    log_event(f"Scan complete - No vulnerabilities found")
    return False, "No SQL vulnerabilities found!"

def manual_test(url, param, custom_value):
    if not url or not param or not custom_value:
        return False, "All fields are required!"

    log_event(f"Manual SQL test - url: {url} param: {param} value: {custom_value}")

    result = test_input(url, param, custom_value)

    if result:
        log_event(f"Vulnerability found with manual input: {custom_value}")
        return True, f"[+]Vulnerable! Input: {custom_value} triggered SQL error!"
    else:
        log_event(f"No vulnerability with manual input: {custom_value}")
        return False, f"[+] Safe! No SQL error with: {custom_value}"