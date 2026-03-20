import subprocess
from modules.logger import log_event

# store current process so we can stop it
current_process = None

def run_command(command, callback):
    global current_process

    try:
        log_event(f"Terminal command: {command}")

        current_process = subprocess.Popen(
            command,
            shell=True,                    # allows running any shell command
            stdout=subprocess.PIPE,        # capture output
            stderr=subprocess.PIPE,        # capture errors too
            text=True                      # return strings not bytes
        )

        # read output line by line in real time
        for line in current_process.stdout:
            if line:
                callback(line)

        # read errors if any
        for line in current_process.stderr:
            if line:
                callback(f"ERROR: {line}")

        current_process.wait()
        callback("─" * 50 + "\n")        
        log_event(f"Command finished: {command}")

    except Exception as e:
        callback(f"ERROR: {str(e)}\n")
        log_event(f"Terminal error: {str(e)}")

def stop_command():
    """Stop currently running command"""
    global current_process
    if current_process:
        current_process.kill()
        current_process = None
        log_event("Terminal command stopped by user")