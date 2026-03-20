import tkinter as tk
from modules.Authenticate import LoginLogic
from modules.logger import log_event
from GUI import App

if __name__ == "__main__":
    # Log program start
    log_event("CyberToolKit started")

    # Create main window
    root = tk.Tk()

    # Create logic instance
    logic = LoginLogic()

    # Create GUI and pass logic into it
    app = App(root, logic)

    # Handle window close button
    def on_close():
        log_event("Program closed")
        logic.close()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_close)

    # Start the app
    root.mainloop()
