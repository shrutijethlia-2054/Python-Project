import tkinter as tk
from tkinter import messagebox, filedialog
from tkinter import ttk
from modules.Authenticate import LoginLogic
from modules.logger import log_event

class App:
    def __init__(self, root, logic):
        self.root  = root
        self.logic = logic
        self.root.title("CyberToolKit")
        self.root.geometry("1000x650")
        self.root.resizable(True, True)
        self.root.state("zoomed")

        self.is_dark = False
        self.style   = ttk.Style()

        self.main_frame = tk.Frame(root)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self.root.bind("<F11>", lambda e: self.toggle_fullscreen())
        self.root.bind("<Escape>", self.exit_fullscreen)

        self.sidebar_visible = True

        self.apply_theme()
        self.show_login_page()

    # ══════════════════════════════════════════
    #  THEME
    # ══════════════════════════════════════════
    def apply_theme(self):
        if self.is_dark:
            bg       = "#1e1e1e"
            fg       = "#ffffff"
            entry_bg = "#2d2d2d"
            label_fg = "#eae2e2"
            btn_bg   = "#2d2d2d"
            btn_fg   = "#ffffff"
        else:
            bg       = "#f0f0f0"
            fg       = "#333333"
            entry_bg = "#ffffff"
            label_fg = "#4E4B4B"
            btn_bg   = "#e0e0e0"
            btn_fg   = "#333333"

        self.BG       = bg
        self.FG       = fg
        self.ENTRY_BG = entry_bg
        self.LABEL_FG = label_fg
        self.BTN_BG   = btn_bg
        self.BTN_FG   = btn_fg

        self.root.config(bg=bg)
        self.main_frame.config(bg=bg)

        self.style.configure("TFrame",            background=bg)
        self.style.configure("TLabel",            background=bg,     foreground=fg)
        self.style.configure("TButton",           background=btn_bg, foreground=btn_fg)
        self.style.configure("TEntry",            fieldbackground=entry_bg, foreground=fg)
        self.style.configure("TCheckbutton",      background=bg,     foreground=fg)
        self.style.configure("TRadiobutton",      background=bg,     foreground=fg)
        self.style.configure("TLabelframe",       background=bg,     foreground=fg)
        self.style.configure("TLabelframe.Label", background=bg,     foreground=fg)

    def toggle_theme(self):
        self.is_dark = not self.is_dark
        self.apply_theme()
        self.show_dashboard(self.username)

    def toggle_fullscreen(self):
        current = self.root.attributes("-fullscreen")
        self.root.attributes("-fullscreen", not current)

    def exit_fullscreen(self, event=None):
        self.root.attributes("-fullscreen", False)

    def clear_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # ══════════════════════════════════════════
    #  LOGIN PAGE
    # ══════════════════════════════════════════
    def show_login_page(self):
        self.clear_frame()
        self.main_frame.config(bg=self.BG)

        tk.Label(self.main_frame, text="🛡 CyberToolKit",
                 font=("Arial", 28, "bold"),
                 bg=self.BG, fg="#4D8ED0").pack(pady=(40, 5))

        tk.Label(self.main_frame, text="by Shruti",
                 font=("Segoe Script", 14),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(0, 20))

        tk.Label(self.main_frame, text="🔐 LOGIN",
                 font=("Arial", 24, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=10)

        tk.Label(self.main_frame, text="Username:",
                 font=("Arial", 12),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))
        self.login_username = tk.Entry(self.main_frame, font=("Arial", 12),
                                       width=30, relief=tk.FLAT,
                                       bg=self.ENTRY_BG, fg=self.FG)
        self.login_username.pack(ipady=8)

        tk.Label(self.main_frame, text="Password:",
                 font=("Arial", 12),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(15, 5))
        self.login_password = tk.Entry(self.main_frame, font=("Arial", 12),
                                       width=30, show="●", relief=tk.FLAT,
                                       bg=self.ENTRY_BG, fg=self.FG)
        self.login_password.pack(ipady=8)

        tk.Button(self.main_frame, text="LOGIN",
                  font=("Arial", 12, "bold"),
                  bg="#4CAF50", fg="white", width=30, height=2,
                  border=0, cursor="hand2",
                  command=self.handle_signin).pack(pady=30)

        tk.Button(self.main_frame, text="Don't have account? SIGN UP",
                  font=("Arial", 10),
                  bg=self.BG, fg="#2196F3", border=0,
                  cursor="hand2",
                  command=self.show_signup_page).pack()

    # ══════════════════════════════════════════
    #  SIGNUP PAGE
    # ══════════════════════════════════════════
    def show_signup_page(self):
        self.clear_frame()
        self.main_frame.config(bg=self.BG)

        tk.Label(self.main_frame, text="🛡 CyberToolKit",
                 font=("Arial", 28, "bold"),
                 bg=self.BG, fg="#4D8ED0").pack(pady=(40, 5))

        tk.Label(self.main_frame, text="by Shruti",
                 font=("Segoe Script", 14),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(0, 20))

        tk.Label(self.main_frame, text="📝 SIGN UP",
                 font=("Arial", 24, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=10)

        tk.Label(self.main_frame, text="Create Username:",
                 font=("Arial", 12),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))
        self.signup_username = tk.Entry(self.main_frame, font=("Arial", 12),
                                        width=30, relief=tk.FLAT,
                                        bg=self.ENTRY_BG, fg=self.FG)
        self.signup_username.pack(ipady=8)

        tk.Label(self.main_frame, text="Create Password:",
                 font=("Arial", 12),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(15, 5))
        self.signup_password = tk.Entry(self.main_frame, font=("Arial", 12),
                                        width=30, show="●", relief=tk.FLAT,
                                        bg=self.ENTRY_BG, fg=self.FG)
        self.signup_password.pack(ipady=8)

        tk.Label(self.main_frame, text="Confirm Password:",
                 font=("Arial", 12),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(15, 5))
        self.signup_confirm = tk.Entry(self.main_frame, font=("Arial", 12),
                                       width=30, show="●", relief=tk.FLAT,
                                       bg=self.ENTRY_BG, fg=self.FG)
        self.signup_confirm.pack(ipady=8)

        tk.Button(self.main_frame, text="SIGN UP",
                  font=("Arial", 12, "bold"),
                  bg="#2196F3", fg="white", width=30, height=2,
                  border=0, cursor="hand2",
                  command=self.handle_signup).pack(pady=30)

        tk.Button(self.main_frame, text="Already have account? LOGIN",
                  font=("Arial", 10),
                  bg=self.BG, fg="#4CAF50", border=0,
                  cursor="hand2",
                  command=self.show_login_page).pack()

    # ══════════════════════════════════════════
    #  DASHBOARD
    # ══════════════════════════════════════════
    def show_dashboard(self, username):
        self.clear_frame()
        self.username = username
        self.main_frame.config(bg=self.BG)

        # ── Top Bar ─────────────────────────────
        top_bar = tk.Frame(self.main_frame, bg="#2c3e50", height=60)
        top_bar.pack(fill=tk.X)
        top_bar.pack_propagate(False)

        tk.Button(top_bar, text="☰", font=("Arial", 18),
                  bg="#2c3e50", fg="white", border=0,
                  cursor="hand2",
                  command=self.toggle_sidebar).pack(side=tk.LEFT, padx=10)

        tk.Label(top_bar, text=f"🛡 CyberToolKit  |  👤 {username}",
                 font=("Arial", 13, "bold"),
                 bg="#2c3e50", fg="white").pack(side=tk.LEFT, padx=10)

        tk.Button(top_bar, text="📸 Screenshot",
                  font=("Arial", 11, "bold"),
                  bg="#4CAF50", fg="white", border=0,
                  cursor="hand2", padx=15,
                  command=self.quick_screenshot).pack(side=tk.LEFT, padx=15)

        other_btn = tk.Button(top_bar, text="📂 Other Files ▾",
                              font=("Arial", 12),
                              bg="#2c3e50", fg="white",
                              border=0, activebackground="#34495e",
                              cursor="hand2")
        other_btn.pack(side=tk.LEFT, padx=5)
        other_btn.bind("<Button-1>",
                       lambda e: self.show_other_files_menu(other_btn))

        tk.Button(top_bar,
                  text="🌙 Dark" if not self.is_dark else "☀ Light",
                  font=("Arial", 11, "bold"),
                  bg="#34495e", fg="white", border=0,
                  cursor="hand2", padx=10,
                  command=self.toggle_theme).pack(side=tk.LEFT, padx=5)

        tk.Button(top_bar, text="🚪 Logout",
                  font=("Arial", 11, "bold"),
                  bg="#b33527", fg="white", border=0,
                  cursor="hand2", padx=10,
                  command=self.show_login_page).pack(side=tk.RIGHT, padx=15)

        # ── Body ────────────────────────────────
        self.body_frame = tk.Frame(self.main_frame, bg=self.BG)
        self.body_frame.pack(fill=tk.BOTH, expand=True)

        # ── Sidebar ─────────────────────────────
        self.sidebar = tk.Frame(self.body_frame, bg="#1a252f", width=200)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar.pack_propagate(False)
        self.build_sidebar()

        # ── Content ─────────────────────────────
        self.content_frame = tk.Frame(self.body_frame, bg=self.BG)
        self.content_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.show_welcome()

    def build_sidebar(self):
        for widget in self.sidebar.winfo_children():
            widget.destroy()

        tk.Label(self.sidebar, text="MENU",
                 font=("Arial", 9), bg="#1a252f",
                 fg="#7f8c8d").pack(pady=(15, 5), padx=15, anchor="w")

        sidebar_buttons = [
            ("🌐  IP Finder",        self.show_ip_finder),
            ("🔍  Port Scanner",     self.show_port_scanner),
            ("🕵  Sub Domain",       self.show_subdomain),
            ("🔓  Brute Force",      self.show_brute_force),
            ("💉  SQL Injection",    self.show_sql_injection),
            ("💻  Terminal",         self.show_terminal),
            ("📁  File Organizer",   self.show_file_organizer),
            ("📧  Email Sender",     self.show_email_sender),
            ("⏰  Scheduler",        self.show_scheduler),
            ("🔑  Password Checker", self.show_password_checker),
        ]

        for text, command in sidebar_buttons:
            btn = tk.Button(self.sidebar, text=text,
                            font=("Arial", 12,""),
                            bg="#1a252f", fg="white",
                            border=0, anchor="w",
                            activebackground="#2c3e50",
                            activeforeground="white",
                            cursor="hand2",
                            width=20,
                            command=command)
            btn.pack(fill=tk.X, padx=10, pady=2, ipady=8)

    def toggle_sidebar(self):
        if self.sidebar_visible:
            self.sidebar.pack_forget()
            self.sidebar_visible = False
        else:
            self.sidebar.pack(side=tk.LEFT, fill=tk.Y,
                              before=self.content_frame)
            self.sidebar_visible = True

    # ══════════════════════════════════════════
    #  WELCOME
    # ══════════════════════════════════════════
    def show_welcome(self):
        self.clear_content()

        tk.Label(self.content_frame, text="🛡 CyberToolKit",
                 font=("Arial", 22, "bold"),
                 bg=self.BG, fg="#4D8ED0").pack(pady=(60, 5))

        tk.Label(self.content_frame,
                 text=f"Welcome, {self.username}! 🎉",
                 font=("Arial", 22, "bold"),
                 bg=self.BG, fg="#4CAF50").pack(pady=5)

        tk.Label(self.content_frame,
                 text="Select a feature from the sidebar.",
                 font=("Arial", 13),
                 bg=self.BG, fg=self.LABEL_FG).pack()

    # ══════════════════════════════════════════
    #  QUICK SCREENSHOT
    # ══════════════════════════════════════════
    def quick_screenshot(self):
        from modules.Screenshot import take_screenshot
        try:
            result = take_screenshot()
            messagebox.showinfo("Screenshot", f"✅ Saved: {result}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ══════════════════════════════════════════
    #  OTHER FILES MENU
    # ══════════════════════════════════════════
    def show_other_files_menu(self, button):
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label="🖼 Screenshots",
                         command=self.open_screenshots_window)
        menu.add_command(label="📋 Log File",
                         command=self.open_log_window)
        x = button.winfo_rootx()
        y = button.winfo_rooty() + button.winfo_height()
        menu.post(x, y)

    def open_screenshots_window(self):
        win = tk.Toplevel(self.root)
        win.title("🖼 Screenshots Viewer")
        win.geometry("600x500")
        win.config(bg=self.BG)

        tk.Label(win, text="🖼 Screenshots",
                 font=("Arial", 16, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=15)

        btn_frame = tk.Frame(win, bg=self.BG)
        btn_frame.pack(pady=5)

        list_frame = tk.Frame(win, bg=self.BG)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        screenshots_list = tk.Listbox(
            list_frame, font=("Arial", 11),
            yscrollcommand=scrollbar.set,
            selectbackground="#2196F3",
            bg=self.ENTRY_BG, fg=self.FG,
            relief=tk.FLAT, height=15)
        screenshots_list.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=screenshots_list.yview)

        status = tk.Label(win, text="", font=("Arial", 11),
                          bg=self.BG, fg="#4CAF50")
        status.pack()

        def load():
            from modules.Screenshot import get_all_screenshots
            screenshots_list.delete(0, tk.END)
            files = get_all_screenshots()
            if not files:
                screenshots_list.insert(tk.END, "  No screenshots found!")
                return
            for file in files:
                screenshots_list.insert(tk.END, f"  📸 {file}")
            status.config(text=f"Total: {len(files)} screenshots")

        def delete_selected():
            from modules.Screenshot import delete_screenshot
            selected = screenshots_list.curselection()
            if not selected:
                messagebox.showerror("Error", "Please select a screenshot!",
                                     parent=win)
                return
            filename = screenshots_list.get(
                selected[0]).strip().replace("📸 ", "")
            confirm = messagebox.askyesno("Confirm", f"Delete {filename}?",
                                          parent=win)
            if confirm:
                success = delete_screenshot(filename)
                if success:
                    status.config(text=f"✅ Deleted: {filename}")
                    load()
                else:
                    messagebox.showerror("Error", "File not found!", parent=win)

        tk.Button(btn_frame, text="🔄 Refresh", font=("Arial", 10),
                  bg="#2196F3", fg="white", border=0,
                  cursor="hand2", width=12,
                  command=load).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="🗑 Delete Selected", font=("Arial", 10),
                  bg="#f44336", fg="white", border=0,
                  cursor="hand2", width=15,
                  command=delete_selected).pack(side=tk.LEFT, padx=5)
        load()

    def open_log_window(self):
        win = tk.Toplevel(self.root)
        win.title("📋 Log Viewer")
        win.geometry("700x500")
        win.config(bg=self.BG)

        tk.Label(win, text="📋 Log File",
                 font=("Arial", 16, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=15)

        btn_frame = tk.Frame(win, bg=self.BG)
        btn_frame.pack(pady=5)

        log_frame = tk.Frame(win, bg=self.BG)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        log_text = tk.Text(log_frame, font=("Courier", 10),
                           yscrollcommand=scrollbar.set,
                           relief=tk.FLAT, bg="#1e1e1e",
                           fg="#00ff00", state=tk.DISABLED)
        log_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=log_text.yview)

        status = tk.Label(win, text="", font=("Arial", 11),
                          bg=self.BG, fg="#555")
        status.pack(pady=5)

        def load():
            log_text.config(state=tk.NORMAL)
          
            try:
                with open("Log.log", "r", encoding="utf-8") as f:
                    lines = f.readlines()
                if not lines:
                    log_text.insert(tk.END, "No logs found!")
                else:
                    for line in lines:
                        log_text.insert(tk.END, line)
                    log_text.see(tk.END)
                    status.config(text=f"Total: {len(lines)} log entries")
            except FileNotFoundError:
                log_text.insert(tk.END, "Log file not found!")
            log_text.config(state=tk.DISABLED)

        

        tk.Button(btn_frame, text="🔄 Refresh", font=("Arial", 10),
                  bg="#2196F3", fg="white", border=0,
                  cursor="hand2", width=12,
                  command=load).pack(side=tk.LEFT, padx=5)
        
        load()

    # ══════════════════════════════════════════
    #  FILE ORGANIZER
    # ══════════════════════════════════════════
    def show_file_organizer(self):
        self.clear_content()

        tk.Label(self.content_frame, text="📁 File Organizer",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=20)

        tk.Label(self.content_frame, text="Select Folder to Organize:",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack()

        path_frame = tk.Frame(self.content_frame, bg=self.BG)
        path_frame.pack(pady=5)

        self.organizer_path = tk.Entry(path_frame, font=("Arial", 11),
                                       width=40, relief=tk.FLAT,
                                       bg=self.ENTRY_BG, fg=self.FG)
        self.organizer_path.pack(side=tk.LEFT, ipady=6)
        tk.Button(path_frame, text="Browse", font=("Arial", 10),
                  bg="#ddd", border=0, cursor="hand2",
                  command=lambda: self.browse_folder(
                      self.organizer_path)).pack(side=tk.LEFT, padx=5)

        tk.Button(self.content_frame, text="📁 Organize Files",
                  font=("Arial", 12, "bold"), bg="#009688", fg="white",
                  width=25, height=2, border=0, cursor="hand2",
                  command=self.organize_files).pack(pady=20)

        self.organizer_status = tk.Label(self.content_frame, text="",
                                         font=("Arial", 11),
                                         bg=self.BG, fg="#4CAF50")
        self.organizer_status.pack()

    def organize_files(self):
        from modules.file_organizer import organize
        path = self.organizer_path.get()
        if not path:
            messagebox.showerror("Error", "Please select a folder!")
            return
        try:
            organize(path)
            self.organizer_status.config(
                text="✅ Files organized successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ══════════════════════════════════════════
    #  EMAIL SENDER
    # ══════════════════════════════════════════
    def show_email_sender(self):
        self.clear_content()

        tk.Label(self.content_frame, text="📧 Email Sender",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=10)

        tk.Label(self.content_frame, text="Select Sender Type:",
                 font=("Arial", 12),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(5, 5))

        btn_frame = tk.Frame(self.content_frame, bg=self.BG)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="🔒 Default Email",
                  font=("Arial", 12, "bold"), bg="#009688", fg="white",
                  width=18, height=2, border=0, cursor="hand2",
                  command=self.show_default_email).pack(side=tk.LEFT, padx=10)

        tk.Button(btn_frame, text="✉ Custom Email",
                  font=("Arial", 12, "bold"), bg="#66AEB8", fg="white",
                  width=18, height=2, border=0, cursor="hand2",
                  command=self.show_custom_email).pack(side=tk.LEFT, padx=10)

        canvas_frame = tk.Frame(self.content_frame, bg=self.BG)
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        self.email_canvas = tk.Canvas(canvas_frame, bg=self.BG,
                                      highlightthickness=0)
        email_scrollbar = tk.Scrollbar(canvas_frame, orient=tk.VERTICAL,
                                       command=self.email_canvas.yview)

        self.email_section = tk.Frame(self.email_canvas, bg=self.BG)
        self.email_section.bind(
            "<Configure>",
            lambda e: self.email_canvas.configure(
                scrollregion=self.email_canvas.bbox("all")))

        self.email_canvas.create_window((0, 0),
                                        window=self.email_section,
                                        anchor="nw")
        self.email_canvas.configure(yscrollcommand=email_scrollbar.set)
        self.email_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        email_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.email_canvas.bind_all(
            "<MouseWheel>",
            lambda e: self.email_canvas.yview_scroll(
                int(-1*(e.delta/120)), "units"))

        self.email_status = tk.Label(self.content_frame, text="",
                                     font=("Arial", 11),
                                     bg=self.BG, fg="#66AEB8")
        self.email_status.pack(pady=5)

    def show_default_email(self):
        for widget in self.email_section.winfo_children():
            widget.destroy()

        default_frame = tk.LabelFrame(
            self.email_section,
            text="  Send from Default Email  ",
            font=("Arial", 10, "bold"),
            bg=self.BG, fg="#009688", padx=15, pady=10)
        default_frame.pack(fill=tk.X, padx=30, pady=10)

        tk.Label(default_frame, text="Send To:",
                 font=("Arial", 11), bg=self.BG, fg=self.LABEL_FG).pack()
        self.default_to = tk.Entry(default_frame, font=("Poppines", 11),
                                   width=40, relief=tk.FLAT,
                                   bg=self.ENTRY_BG, fg=self.FG)
        self.default_to.pack(ipady=6, pady=3)
        self.default_to.insert(0, "kishujethlia254@gmail.com")


        tk.Label(default_frame, text="Subject:",
                 font=("Arial", 11), bg=self.BG, fg=self.LABEL_FG).pack()
        self.default_subject = tk.Entry(default_frame, font=("Poppines", 11),
                                        width=40, relief=tk.FLAT,
                                        bg=self.ENTRY_BG, fg=self.FG)
        self.default_subject.pack(ipady=6, pady=3)
        self.default_subject.insert(0, "Welcome mail")

        tk.Label(default_frame, text="Message:",
                 font=("Arial", 11), bg=self.BG, fg=self.LABEL_FG).pack()
        self.default_body = tk.Text(default_frame, font=("Poppines", 11),
                                    width=40, height=4, relief=tk.FLAT,
                                    bg=self.ENTRY_BG, fg=self.FG)
        self.default_body.pack(ipady=6, pady=3)

        tk.Button(default_frame, text="📧 Send from Default",
                  font=("Arial", 11, "bold"), bg="#009688", fg="white",
                  width=22, height=2, border=0, cursor="hand2",
                  command=self.send_default_email).pack(pady=10)

    def show_custom_email(self):
        for widget in self.email_section.winfo_children():
            widget.destroy()

        custom_frame = tk.LabelFrame(
            self.email_section,
            text="  Send from Custom Email  ",
            font=("Arial", 10, "bold"),
            bg=self.BG, fg="#66AEB8", padx=15, pady=10)
        custom_frame.pack(fill=tk.X, padx=30, pady=10)

        fields = [
            ("Your Gmail:",    "custom_from",    False),
            ("App Password:",  "custom_pass",    True),
            ("Send To:",       "custom_to",      False),
            ("Subject:",       "custom_subject", False),
        ]
        for label_text, attr, hide in fields:
            tk.Label(custom_frame, text=label_text,
                     font=("Arial", 11), bg=self.BG,
                     fg=self.LABEL_FG).pack()
            entry = tk.Entry(custom_frame, font=("Poppines", 11),
                             width=40, relief=tk.FLAT,
                             bg=self.ENTRY_BG, fg=self.FG,
                             show="●" if hide else "")
            entry.pack(ipady=6, pady=3)
            setattr(self, attr, entry)

        tk.Label(custom_frame, text="Message:",
                 font=("Arial", 11), bg=self.BG, fg=self.LABEL_FG).pack()
        self.custom_body = tk.Text(custom_frame, font=("Poppines", 11),
                                   width=40, height=4, relief=tk.FLAT,
                                   bg=self.ENTRY_BG, fg=self.FG)
        self.custom_body.pack(pady=3)

        tk.Button(custom_frame, text="📧 Send Email",
                  font=("Arial", 11, "bold"), bg="#66AEB8", fg="white",
                  width=22, height=2, border=0, cursor="hand2",
                  command=self.send_custom_email).pack(pady=10)

    def send_default_email(self):
        from modules.email_sender import send_default
        to      = self.default_to.get().strip()
        subject = self.default_subject.get().strip()
        body    = self.default_body.get("1.0", tk.END)
        if not to or not subject:
            messagebox.showerror("Error", "Please fill all fields!")
            return
        success, message = send_default(to, subject, body)
        if success:
            self.email_status.config(text=f"✅ {message}", fg="#4CAF50")
        else:
            messagebox.showerror("Error", message)

    def send_custom_email(self):
        from modules.email_sender import send_email
        try:
            success, message = send_email(
                from_email = self.custom_from.get(),
                password   = self.custom_pass.get(),
                to_email   = self.custom_to.get(),
                subject    = self.custom_subject.get(),
                body       = self.custom_body.get("1.0", tk.END)
            )
            if success:
                self.email_status.config(text=f"✅ {message}", fg="#4CAF50")
            else:
                messagebox.showerror("Error", message)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ══════════════════════════════════════════
    #  SCHEDULER
    # ══════════════════════════════════════════
    def show_scheduler(self):
        self.clear_content()

        tk.Label(self.content_frame, text="⏰ Scheduler",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=20)

        # show live status when returning to page
        from modules.task_scheduler import get_status
        is_running = get_status()

        tk.Label(self.content_frame, text="Run Every (minutes):",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))
        self.schedule_interval = tk.Entry(self.content_frame,
                                          font=("Arial", 11),
                                          width=10, relief=tk.FLAT,
                                          bg=self.ENTRY_BG, fg=self.FG)
        self.schedule_interval.pack(ipady=6)
        self.schedule_interval.insert(0, "5")

        tk.Label(self.content_frame, text="Select Task:",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(15, 5))

        self.selected_task = tk.StringVar()
        self.selected_task.set("Take Screenshot")

        tasks = ["Take Screenshot", "Organize Files"]
        tk.OptionMenu(self.content_frame, self.selected_task,
                      *tasks,
                      command=self.show_task_fields).pack(pady=5)

        self.task_fields_frame = tk.Frame(self.content_frame, bg=self.BG)
        self.task_fields_frame.pack(pady=10)

        self.show_task_fields("Take Screenshot")

        btn_frame = tk.Frame(self.content_frame, bg=self.BG)
        btn_frame.pack(pady=15)

        tk.Button(btn_frame, text="▶ Start",
                  font=("Arial", 12, "bold"), bg="#28A326", fg="white",
                  width=15, height=2, border=0, cursor="hand2",
                  command=self.start_scheduler).pack(side=tk.LEFT, padx=10)

        tk.Button(btn_frame, text="⏹ Stop",
                  font=("Arial", 12, "bold"), bg="#e82f21", fg="white",
                  width=15, height=2, border=0, cursor="hand2",
                  command=self.stop_scheduler).pack(side=tk.LEFT, padx=10)

        self.scheduler_status = tk.Label(
            self.content_frame,
            text="Status: Running in Background ✅" if is_running else "Status: Stopped ⏹",
            font=("Arial", 11), bg=self.BG,
            fg="#4CAF50" if is_running else "#f44336")
        self.scheduler_status.pack(pady=10)

    def show_task_fields(self, selected):
        for widget in self.task_fields_frame.winfo_children():
            widget.destroy()

        if selected == "Take Screenshot":
            tk.Label(self.task_fields_frame, text="Save Location:",
                     font=("Arial", 11),
                     bg=self.BG, fg=self.LABEL_FG).pack(pady=(5, 3))
            path_frame = tk.Frame(self.task_fields_frame, bg=self.BG)
            path_frame.pack()
            self.sched_screenshot_path = tk.Entry(
                path_frame, font=("Arial", 11),
                width=30, relief=tk.FLAT,
                bg=self.ENTRY_BG, fg=self.FG)
            self.sched_screenshot_path.pack(side=tk.LEFT, ipady=6)
            self.sched_screenshot_path.insert(0, "Screenshots/")
            tk.Button(path_frame, text="Browse", font=("Arial", 10),
                      bg="#ddd", border=0, cursor="hand2",
                      command=lambda: self.browse_folder(
                          self.sched_screenshot_path)).pack(
                side=tk.LEFT, padx=5)

        elif selected == "Organize Files":
            tk.Label(self.task_fields_frame, text="Folder to Organize:",
                     font=("Arial", 11),
                     bg=self.BG, fg=self.LABEL_FG).pack(pady=(5, 3))
            path_frame = tk.Frame(self.task_fields_frame, bg=self.BG)
            path_frame.pack()
            self.sched_organize_path = tk.Entry(
                path_frame, font=("Arial", 11),
                width=30, relief=tk.FLAT,
                bg=self.ENTRY_BG, fg=self.FG)
            self.sched_organize_path.pack(side=tk.LEFT, ipady=6)
            tk.Button(path_frame, text="Browse", font=("Arial", 10),
                      bg="#ddd", border=0, cursor="hand2",
                      command=lambda: self.browse_folder(
                          self.sched_organize_path)).pack(
                side=tk.LEFT, padx=5)

    def start_scheduler(self):
        from modules.task_scheduler import start_schedule
        from modules.Screenshot import take_screenshot
        from modules.file_organizer import organize
        try:
            interval = int(self.schedule_interval.get())
            selected = self.selected_task.get()
            if selected == "Take Screenshot":
                path = self.sched_screenshot_path.get()
                job  = lambda: take_screenshot(path)
            elif selected == "Organize Files":
                path = self.sched_organize_path.get()
                if not path:
                    messagebox.showerror("Error", "Please select a folder!")
                    return
                job = lambda: organize(path)
            start_schedule(interval, job)
            self.scheduler_status.config(
                text=f"Status: Running '{selected}' every {interval} min ✅",
                fg="#4CAF50")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def stop_scheduler(self):
        from modules.task_scheduler import stop_schedule
        try:
            stop_schedule()
            self.scheduler_status.config(
                text="Status: Stopped ⏹", fg="#f44336")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ══════════════════════════════════════════
    #  IP FINDER
    # ══════════════════════════════════════════
    def show_ip_finder(self):
        self.clear_content()

        tk.Label(self.content_frame, text="🌐 IP Finder",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=20)

        tk.Label(self.content_frame, text="Enter Domain Name:",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))
        self.ip_domain = tk.Entry(self.content_frame, font=("Arial", 12),
                                  width=35, relief=tk.FLAT,
                                  bg=self.ENTRY_BG, fg=self.FG)
        self.ip_domain.pack(ipady=8)
        self.ip_domain.insert(0, "google.com")

        tk.Button(self.content_frame, text="🔍 Find IP",
                  font=("Arial", 12, "bold"), bg="#009688", fg="white",
                  width=25, height=2, border=0, cursor="hand2",
                  command=self.find_ip).pack(pady=20)

        self.ip_result = tk.Label(self.content_frame, text="",
                                  font=("Arial", 14, "bold"),
                                  bg=self.BG, fg="#2196F3")
        self.ip_result.pack()

    def find_ip(self):
        from modules.IP_finder import get_ip
        domain = self.ip_domain.get().strip()
        if not domain:
            messagebox.showerror("Error", "Please enter a domain name!")
            return
        success, result = get_ip(domain)
        if success:
            self.ip_result.config(
                text=f"✅ IP Address: {result}", fg="#4CAF50")
        else:
            self.ip_result.config(text=f"❌ {result}", fg="#f44336")

    # ══════════════════════════════════════════
    #  PORT SCANNER
    # ══════════════════════════════════════════
    def show_port_scanner(self):
        self.clear_content()

        tk.Label(self.content_frame, text="🔍 Port Scanner",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=15)

        tk.Label(self.content_frame, text="Target (IP or Domain):",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))
        self.port_target = tk.Entry(self.content_frame, font=("Arial", 12),
                                    width=35, relief=tk.FLAT,
                                    bg=self.ENTRY_BG, fg=self.FG)
        self.port_target.pack(ipady=8)

        tk.Label(self.content_frame, text="── Single Port ──",
                 font=("Arial", 11, "bold"),
                 bg=self.BG, fg="#888").pack(pady=(15, 5))
        self.single_port_entry = tk.Entry(self.content_frame,
                                          font=("Arial", 11),
                                          width=10, relief=tk.FLAT,
                                          bg=self.ENTRY_BG, fg=self.FG)
        self.single_port_entry.pack(ipady=6)
        self.single_port_entry.insert(0, "80")

        tk.Button(self.content_frame, text="🔍 Scan Single Port",
                  font=("Arial", 11, "bold"), bg="#009688", fg="white",
                  width=25, height=2, border=0, cursor="hand2",
                  command=self.scan_single).pack(pady=8)

        tk.Label(self.content_frame, text="── Port Range ──",
                 font=("Arial", 11, "bold"),
                 bg=self.BG, fg="#888").pack(pady=(10, 5))

        range_frame = tk.Frame(self.content_frame, bg=self.BG)
        range_frame.pack()

        tk.Label(range_frame, text="Start:", font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(side=tk.LEFT)
        self.start_port = tk.Entry(range_frame, font=("Arial", 11),
                                   width=8, relief=tk.FLAT,
                                   bg=self.ENTRY_BG, fg=self.FG)
        self.start_port.pack(side=tk.LEFT, ipady=6, padx=5)
        self.start_port.insert(0, "1")

        tk.Label(range_frame, text="End:", font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(side=tk.LEFT)
        self.end_port = tk.Entry(range_frame, font=("Arial", 11),
                                 width=8, relief=tk.FLAT,
                                 bg=self.ENTRY_BG, fg=self.FG)
        self.end_port.pack(side=tk.LEFT, ipady=6, padx=5)
        self.end_port.insert(0, "100")

        tk.Button(self.content_frame, text="🔍 Scan Port Range",
                  font=("Arial", 11, "bold"), bg="#62AFC7", fg="white",
                  width=25, height=2, border=0, cursor="hand2",
                  command=self.scan_range).pack(pady=8)

        tk.Button(self.content_frame, text="🗑 Clear Output",
                  font=("Arial", 11, "bold"), bg="#607D8B", fg="white",
                  width=25, height=2, border=0, cursor="hand2",
                  command=self.clear_port_output).pack(pady=5)

        self.port_result = tk.Label(self.content_frame, text="",
                                    font=("Arial", 11),
                                    bg=self.BG, fg="#4CAF50")
        self.port_result.pack(pady=5)

    def scan_single(self):
        from modules.port_scanner import single_port
        target = self.port_target.get().strip()
        if not target:
            messagebox.showerror("Error", "Please enter a target!")
            return
        try:
            port = int(self.single_port_entry.get())
            success, result = single_port(target, port)
            self.port_result.config(
                text=result,
                fg="#4CAF50" if success else "#f44336")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def scan_range(self):
        from modules.port_scanner import range_port
        target = self.port_target.get().strip()
        if not target:
            messagebox.showerror("Error", "Please enter a target!")
            return
        try:
            start = int(self.start_port.get())
            end   = int(self.end_port.get())
            success, result = range_port(target, start, end)
            if success:
                self.port_result.config(
                    text=f"✅ Open ports: {result}" if result
                    else "No open ports found",
                    fg="#4CAF50" if result else "#f44336")
            else:
                messagebox.showerror("Error", str(result))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def clear_port_output(self):
        self.port_result.config(text="")
        self.port_target.delete(0, tk.END)
        self.single_port_entry.delete(0, tk.END)
        self.single_port_entry.insert(0, "80")
        self.start_port.delete(0, tk.END)
        self.start_port.insert(0, "1")
        self.end_port.delete(0, tk.END)
        self.end_port.insert(0, "100")

    # ══════════════════════════════════════════
    #  BRUTE FORCE
    # ══════════════════════════════════════════
    def show_brute_force(self):
        self.clear_content()

        tk.Label(self.content_frame, text="🔓 Brute Force Demo",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=15)

        # ── Step 1 ───────────────────────────────
        step1 = tk.LabelFrame(self.content_frame,
                              text="  Enter Password Size  ",
                              font=("Arial", 10, "bold"),
                              bg=self.BG, fg="#2196F3",
                              padx=15, pady=10)
        step1.pack(fill=tk.X, padx=40, pady=10)

        tk.Label(step1,
                 text="How many characters is the password?",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack()

        self.bf_size = tk.Entry(step1, font=("Arial", 12),
                                width=10, relief=tk.FLAT,
                                bg=self.ENTRY_BG, fg=self.FG)
        self.bf_size.pack(ipady=6, pady=5)

        # ── Step 2 ───────────────────────────────
        step2 = tk.LabelFrame(self.content_frame,
                              text="  Select Password Type  ",
                              font=("Arial", 10, "bold"),
                              bg=self.BG, fg="#009688",
                              padx=15, pady=10)
        step2.pack(fill=tk.X, padx=40, pady=10)

        tk.Label(step2,
                 text="What type of characters does the password have?",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack()

        self.bf_charset = tk.StringVar()
        self.bf_charset.set("Only Numbers")

        options = [
            ("🔢  Only Numbers",               "Only Numbers"),
            ("🔡  Only Letters",               "Only Letters"),
            ("🔣  Letters + Numbers",          "Letters + Numbers"),
            ("💥  Letters + Numbers + Symbols","Letters + Numbers + Symbols"),
        ]
        for label, value in options:
            tk.Radiobutton(step2, text=label,
                           variable=self.bf_charset,
                           value=value,
                           font=("Arial", 11),
                           bg=self.BG, fg=self.FG,
                           selectcolor=self.ENTRY_BG,
                           activebackground=self.BG).pack(
                anchor="w", pady=2)

        # ── Step 3 ───────────────────────────────
        step3 = tk.LabelFrame(self.content_frame,
                              text="  Enter Password to Crack  ",
                              font=("Arial", 10, "bold"),
                              bg=self.BG, fg="#4CAF50",
                              padx=15, pady=10)
        step3.pack(fill=tk.X, padx=40, pady=10)

        tk.Label(step3,
                 text="Type the password you want to crack:",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack()

        self.bf_password = tk.Entry(step3, font=("Arial", 12),
                                    width=30, relief=tk.FLAT,
                                    bg=self.ENTRY_BG, fg=self.FG)
        self.bf_password.pack(ipady=6, pady=5)

        # ── Buttons ──────────────────────────────
        btn_frame = tk.Frame(self.content_frame, bg=self.BG)
        btn_frame.pack(pady=15)

        tk.Button(btn_frame, text="▶ Start",
                  font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                  width=15, height=2, border=0, cursor="hand2",
                  command=self.start_brute_force).pack(
            side=tk.LEFT, padx=10)

        tk.Button(btn_frame, text="⏹ Stop",
                  font=("Arial", 12, "bold"), bg="#f44336", fg="white",
                  width=15, height=2, border=0, cursor="hand2",
                  command=self.stop_brute_force).pack(
            side=tk.LEFT, padx=10)

        self.bf_status = tk.Label(self.content_frame, text="",
                                  font=("Arial", 11),
                                  bg=self.BG, fg="#555")
        self.bf_status.pack(pady=10)

    def start_brute_force(self):
        import threading
        import string
        from modules.brute_force import hash_password, brute_force

        password = self.bf_password.get().strip()
        charset  = self.bf_charset.get()

        # ── Validation 1 — empty ─────────────────
        if not password:
            messagebox.showerror("Error",
                                 "Please enter a password in Step 3!")
            return

        try:
            size = int(self.bf_size.get())
        except ValueError:
            messagebox.showerror("Error",
                                 "Please enter a valid number in Step 1!")
            return

        # ── Validation 2 — size mismatch ─────────
        if len(password) != size:
            messagebox.showerror(
                "Size Mismatch! ❌",
                f"You said password size is {size}\n"
                f"but '{password}' has {len(password)} characters!\n\n"
                f"Please fix Step 1 or Step 3!")
            return

        # ── Validation 3 — charset mismatch ──────
        has_letters = any(c in string.ascii_letters  for c in password)
        has_digits  = any(c in string.digits         for c in password)
        has_symbols = any(c in string.punctuation    for c in password)

        error = None
        if charset == "Only Numbers" and (has_letters or has_symbols):
            error = ("You selected 'Only Numbers'\n"
                     "but password contains letters or symbols!\n\n"
                     "Please fix Step 2 or Step 3!")
        elif charset == "Only Letters" and (has_digits or has_symbols):
            error = ("You selected 'Only Letters'\n"
                     "but password contains digits or symbols!\n\n"
                     "Please fix Step 2 or Step 3!")
        elif charset == "Letters + Numbers" and has_symbols:
            error = ("You selected 'Letters + Numbers'\n"
                     "but password contains symbols!\n\n"
                     "Please fix Step 2 or Step 3!")

        if error:
            messagebox.showerror("Charset Mismatch! ❌", error)
            return

        # ── All good — start! ─────────────────────
        target_hash = hash_password(password)
        self.bf_status.config(
            text="Status: Running... ⏳", fg="#FF9800")

        def update_status(message, result):
            self.bf_status.config(
                text=message,
                fg="#4CAF50" if result else "#555")

        thread = threading.Thread(
            target=brute_force,
            args=(target_hash, size, charset, update_status))
        thread.daemon = True
        thread.start()

    def stop_brute_force(self):
        from modules.brute_force import stop_brute_force
        stop_brute_force()
        self.bf_status.config(
            text="Status: Stopped ⏹", fg="#f44336")

    # ══════════════════════════════════════════
    #  SUBDOMAIN SCANNER
    # ══════════════════════════════════════════
    def show_subdomain(self):
        self.clear_content()

        tk.Label(self.content_frame, text="🕵 Subdomain Scanner",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=20)

        tk.Label(self.content_frame, text="Enter Domain:",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))
        self.sub_domain_entry = tk.Entry(self.content_frame,
                                         font=("Arial", 12),
                                         width=35, relief=tk.FLAT,
                                         bg=self.ENTRY_BG, fg=self.FG)
        self.sub_domain_entry.pack(ipady=8)
        self.sub_domain_entry.insert(0, "example.com")

        tk.Label(self.content_frame, text="Wordlist File:",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))
        path_frame = tk.Frame(self.content_frame, bg=self.BG)
        path_frame.pack()

        self.wordlist_path = tk.Entry(path_frame, font=("Arial", 11),
                                      width=35, relief=tk.FLAT,
                                      bg=self.ENTRY_BG, fg=self.FG)
        self.wordlist_path.pack(side=tk.LEFT, ipady=6)
        self.wordlist_path.insert(0, "subdomain.txt")

        tk.Button(path_frame, text="Browse", font=("Arial", 10),
                  bg="#ddd", border=0, cursor="hand2",
                  command=self.browse_wordlist).pack(side=tk.LEFT, padx=5)

        tk.Button(self.content_frame, text="🔍 Start Scan",
                  font=("Arial", 12, "bold"), bg="#009688", fg="white",
                  width=25, height=2, border=0, cursor="hand2",
                  command=self.start_subdomain_scan).pack(pady=20)

        result_frame = tk.Frame(self.content_frame, bg=self.BG)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=30)

        scrollbar = tk.Scrollbar(result_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.sub_results = tk.Listbox(result_frame, font=("Arial", 11),
                                      yscrollcommand=scrollbar.set,
                                      relief=tk.FLAT, height=8,
                                      bg=self.ENTRY_BG, fg=self.FG,
                                      selectbackground="#009688")
        self.sub_results.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.sub_results.yview)

        self.sub_status = tk.Label(self.content_frame, text="",
                                   font=("Arial", 11),
                                   bg=self.BG, fg="#4CAF50")
        self.sub_status.pack(pady=5)

    def browse_wordlist(self):
        file = filedialog.askopenfilename(
            filetypes=[("Text files", "*.txt")])
        if file:
            self.wordlist_path.delete(0, tk.END)
            self.wordlist_path.insert(0, file)

    def start_subdomain_scan(self):
        import threading
        from modules.subdomain import sub_domain

        domain   = self.sub_domain_entry.get().strip()
        wordlist = self.wordlist_path.get().strip()

        if not domain:
            messagebox.showerror("Error", "Please enter a domain!")
            return

        self.sub_results.delete(0, tk.END)
        self.sub_status.config(text="Scanning... ⏳", fg="#FF9800")

        def update(message, found):
            if found:
                self.sub_results.insert(tk.END, f"  ✅ {message}")
                self.sub_results.see(tk.END)
            else:
                self.sub_status.config(text=message)

        def run():
            success, result = sub_domain(domain, wordlist, callback=update)
            if isinstance(result, list):
                self.sub_status.config(
                    text=f"✅ Done! {len(result)} subdomains found",
                    fg="#4CAF50")
            else:
                self.sub_status.config(
                    text=f"❌ {result}", fg="#f44336")

        thread = threading.Thread(target=run)
        thread.daemon = True
        thread.start()

    # ══════════════════════════════════════════
    #  SQL INJECTION
    # ══════════════════════════════════════════
    def show_sql_injection(self):
        self.clear_content()

        tk.Label(self.content_frame, text="💉 SQL Injection Scanner",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=15)

        tk.Label(self.content_frame, text="Target URL:",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))
        self.sql_url = tk.Entry(self.content_frame, font=("Arial", 12),
                                width=40, relief=tk.FLAT,
                                bg=self.ENTRY_BG, fg=self.FG)
        self.sql_url.pack(ipady=8)
        self.sql_url.insert(0, "https://example.com")

        tk.Label(self.content_frame, text="Parameter:",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))
        self.sql_param = tk.Entry(self.content_frame, font=("Arial", 12),
                                  width=20, relief=tk.FLAT,
                                  bg=self.ENTRY_BG, fg=self.FG)
        self.sql_param.pack(ipady=8)
        self.sql_param.insert(0, "id")

        tk.Button(self.content_frame, text="⚡ Auto Scan",
                  font=("Arial", 11, "bold"), bg="#009688", fg="white",
                  width=25, height=2, border=0, cursor="hand2",
                  command=self.auto_sql_scan).pack(pady=10)

        tk.Label(self.content_frame, text="── Manual Test ──",
                 font=("Arial", 11, "bold"),
                 bg=self.BG, fg="#888").pack(pady=(10, 5))

        self.sql_manual = tk.Entry(self.content_frame, font=("Arial", 12),
                                   width=30, relief=tk.FLAT,
                                   bg=self.ENTRY_BG, fg=self.FG)
        self.sql_manual.pack(ipady=8)
        self.sql_manual.insert(0, "' OR '1'='1")

        tk.Button(self.content_frame, text="🔍 Test Manually",
                  font=("Arial", 11, "bold"), bg="#60BEC5", fg="white",
                  width=25, height=2, border=0, cursor="hand2",
                  command=self.manual_sql_test).pack(pady=8)

        self.sql_status = tk.Label(self.content_frame, text="",
                                   font=("Arial", 12),
                                   bg=self.BG, fg="#555")
        self.sql_status.pack(pady=10)

    def auto_sql_scan(self):
        import threading
        from modules.SQL_Injection import scan

        url   = self.sql_url.get().strip()
        param = self.sql_param.get().strip()

        if not url or not param:
            messagebox.showerror("Error", "URL and parameter required!")
            return

        self.sql_status.config(text="Scanning... ⏳", fg="#FF9800")

        def update(message, result):
            self.sql_status.config(
                text=message,
                fg="#f44336" if result else "#555")

        def run():
            success, result = scan(url, param, callback=update)
            if success:
                messagebox.showwarning(
                    "⚠ Vulnerability Found!",
                    f"Website is VULNERABLE!\n\n"
                    f"URL:       {url}\n"
                    f"Parameter: {param}\n"
                    f"Input:     {result}\n\n"
                    f"This input triggered a SQL error!")
                self.sql_status.config(
                    text=f"⚠ Vulnerable! Triggered by: {result}",
                    fg="#f44336")
            else:
                self.sql_status.config(
                    text="✅ No SQL vulnerabilities found!",
                    fg="#4CAF50")

        thread = threading.Thread(target=run)
        thread.daemon = True
        thread.start()

    def manual_sql_test(self):
        from modules.SQL_Injection import manual_test
        url   = self.sql_url.get().strip()
        param = self.sql_param.get().strip()
        value = self.sql_manual.get().strip()

        if not url or not param or not value:
            messagebox.showerror("Error", "All fields required!")
            return

        success, message = manual_test(url, param, value)
        self.sql_status.config(
            text=message,
            fg="#f44336" if success else "#4CAF50")

    # ══════════════════════════════════════════
    #  PASSWORD CHECKER
    # ══════════════════════════════════════════
    def show_password_checker(self):
        self.clear_content()

        tk.Label(self.content_frame, text="🔑 Password Checker",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=20)

        tk.Label(self.content_frame, text="Enter Password:",
                 font=("Arial", 11),
                 bg=self.BG, fg=self.LABEL_FG).pack(pady=(10, 5))

        self.check_password = tk.Entry(self.content_frame,
                                       font=("Arial", 12),
                                       width=30, relief=tk.FLAT,
                                       bg=self.ENTRY_BG, fg=self.FG)
        self.check_password.pack(ipady=8)
        self.check_password.bind("<KeyRelease>", self.live_check_password)

        self.score_label = tk.Label(self.content_frame,
                                    text="Strength: ",
                                    font=("Arial", 12),
                                    bg=self.BG, fg=self.LABEL_FG)
        self.score_label.pack(pady=(20, 5))

        bar_frame = tk.Frame(self.content_frame, bg="#ddd",
                             width=300, height=20)
        bar_frame.pack()
        bar_frame.pack_propagate(False)

        self.score_bar = tk.Frame(bar_frame, bg="#f44336",
                                  height=20, width=0)
        self.score_bar.pack(side=tk.LEFT)

        self.feedback_label = tk.Label(self.content_frame, text="",
                                       font=("Arial", 11),
                                       bg=self.BG, fg="#f44336")
        self.feedback_label.pack(pady=10)

    def live_check_password(self, event=None):
        from modules.password_checker import check_strength, get_score
        password = self.check_password.get()

        if not password:
            self.score_label.config(text="Strength: ")
            self.score_bar.config(width=0)
            self.feedback_label.config(text="")
            return

        score, label     = get_score(password)
        success, message = check_strength(password)

        bar_width = (score / 5) * 300
        colors = {0: "#f44336", 1: "#f44336",
                  2: "#FF9800", 3: "#FF9800",
                  4: "#4CAF50", 5: "#4CAF50"}

        self.score_bar.config(width=int(bar_width), bg=colors[score])
        self.score_label.config(
            text=f"Strength: {label} ({score}/5)",
            fg=colors[score])
        self.feedback_label.config(
            text=message,
            fg="#4CAF50" if success else "#f44336")

    # ══════════════════════════════════════════
    #  TERMINAL
    # ══════════════════════════════════════════
    def show_terminal(self):
        self.clear_content()

        tk.Label(self.content_frame, text="💻 Terminal",
                 font=("Arial", 18, "bold"),
                 bg=self.BG, fg=self.FG).pack(pady=10)

        output_frame = tk.Frame(self.content_frame, bg="#1e1e1e")
        output_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=5)

        scrollbar = tk.Scrollbar(output_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.terminal_output = tk.Text(
            output_frame,
            font=("Courier", 11),
            bg="#1e1e1e", fg="#00ff00",
            insertbackground="white",
            yscrollcommand=scrollbar.set,
            relief=tk.FLAT,
            state=tk.DISABLED)
        self.terminal_output.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.terminal_output.yview)

        input_frame = tk.Frame(self.content_frame, bg="#2c3e50")
        input_frame.pack(fill=tk.X, padx=15, pady=5)

        tk.Label(input_frame, text="C:\\>",
                 font=("Courier", 12, "bold"),
                 bg="#2c3e50", fg="#00ff00").pack(side=tk.LEFT, padx=5)

        self.terminal_input = tk.Entry(
            input_frame,
            font=("Courier", 12),
            bg="#2c3e50", fg="white",
            insertbackground="white",
            relief=tk.FLAT, width=60)
        self.terminal_input.pack(side=tk.LEFT, fill=tk.X,
                                  expand=True, ipady=8, padx=5)
        self.terminal_input.bind("<Return>",
                                  lambda e: self.run_terminal_command())

        btn_frame = tk.Frame(self.content_frame, bg=self.BG)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="▶ Run",
                  font=("Arial", 10, "bold"), bg="#4CAF50", fg="white",
                  width=12, border=0, cursor="hand2",
                  command=self.run_terminal_command).pack(
            side=tk.LEFT, padx=5)

        tk.Button(btn_frame, text="⏹ Stop",
                  font=("Arial", 10, "bold"), bg="#f44336", fg="white",
                  width=12, border=0, cursor="hand2",
                  command=self.stop_terminal_command).pack(
            side=tk.LEFT, padx=5)

        tk.Button(btn_frame, text="🗑 Clear",
                  font=("Arial", 10, "bold"), bg="#607D8B", fg="white",
                  width=12, border=0, cursor="hand2",
                  command=self.clear_terminal).pack(
            side=tk.LEFT, padx=5)

        self.terminal_write("Welcome to Terminal 💻\n")
        self.terminal_write(
            "Type any command and press Enter or click Run\n")
        self.terminal_write("─" * 50 + "\n")
        self.terminal_input.focus()

    def terminal_write(self, text):
        self.terminal_output.config(state=tk.NORMAL)
        self.terminal_output.insert(tk.END, text)
        self.terminal_output.see(tk.END)
        self.terminal_output.config(state=tk.DISABLED)

    def run_terminal_command(self):
        import threading
        from modules.terminal import run_command

        command = self.terminal_input.get().strip()
        if not command:
            return

        self.terminal_write(f"\nC:\\> {command}\n")
        self.terminal_input.delete(0, tk.END)

        thread = threading.Thread(target=run_command,
                                   args=(command, self.terminal_write))
        thread.daemon = True
        thread.start()

    def stop_terminal_command(self):
        from modules.terminal import stop_command
        stop_command()
        self.terminal_write("\n⏹ Command stopped by user\n")

    def clear_terminal(self):
        self.terminal_output.config(state=tk.NORMAL)
        self.terminal_output.delete("1.0", tk.END)
        self.terminal_output.config(state=tk.DISABLED)
        self.terminal_write("Terminal cleared 🗑\n")
        self.terminal_write("─" * 50 + "\n")

    # ══════════════════════════════════════════
    #  HELPERS
    # ══════════════════════════════════════════
    def browse_folder(self, entry_widget):
        folder = filedialog.askdirectory()
        if folder:
            entry_widget.delete(0, tk.END)
            entry_widget.insert(0, folder)

    # ══════════════════════════════════════════
    #  HANDLERS
    # ══════════════════════════════════════════
    def handle_signin(self):
        username = self.login_username.get().strip()
        password = self.login_password.get()
        if not username or not password:
            messagebox.showerror("Error", "All fields are required!")
            return
        success, message = self.logic.signin(username, password)
        if success:
            self.show_dashboard(username)
        else:
            messagebox.showerror("Error", message)

    def handle_signup(self):
        username = self.signup_username.get().strip()
        password = self.signup_password.get()
        confirm  = self.signup_confirm.get()
        if not username or not password or not confirm:
            messagebox.showerror("Error", "All fields are required!")
            return
        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match!")
            return
        success, message = self.logic.signup(username, password)
        if success:
            messagebox.showinfo("Success", message)
            self.show_login_page()
        else:
            messagebox.showerror("Error", message)