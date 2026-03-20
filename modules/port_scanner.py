import socket
from modules.IP_finder import get_ip
from modules.logger import log_event

def get_target(target):
    if not target.replace(".","").isnumeric():
        success, result = get_ip(target)
        if not success:
            return False, "Domain not found!"
        return True, result  
    return True, target  

def single_port(target,port):
   
    success, result = get_target(target)
    if not success:
        return False, result
    target = result
    try:
        sock = socket.socket()
        sock.settimeout(2)
        result = sock.connect_ex((target,port))
        sock.close()
        if result == 0:
            log_event(f"{target}:{port} is Open.")
            return True, f"[+]Port {port} is Open"
        else:
            log_event(f"{target}:{port} is Closed")
            return False, f"[-]Port {port} is Closed"

    except KeyboardInterrupt as e:
            log_event(f"Scan stopped by user")
            return False, str(e)

    except socket.error as e:
        log_event(f"Socket error - {str(e)}")
        return False, str(e)
    
def range_port(target,start_port,end_port):
    
    success, result = get_target(target)
    if not success:
        return False, result
    target = result

    open_ports = []
    try:
        for port in range(start_port,end_port):

            sock = socket.socket()
            sock.settimeout(1)
            result = sock.connect_ex((target,port))
            sock.close()
            if result == 0:
                log_event(f"[+]{target}:{port} is Open.")
                open_ports.append(port)

        log_event(f"Scan complete - {len(open_ports)} open ports found")
        return True, open_ports 
           

    except KeyboardInterrupt as e:
            log_event(f"Scan stopped by user")
            return False, open_ports

    except socket.error as e:
        log_event(f"Socket error - {str(e)}")
        return False, str(e)
    

