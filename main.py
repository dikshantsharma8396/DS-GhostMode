import customtkinter as ctk
import threading
import time
import proxy_manager
import rotator_engine

# UI Theme Setup
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class VPNRotatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("DS-GhostMode Free VPN & IP Changer")
        self.geometry("600x500")
        self.resizable(False, False)

        # State Variables
        self.is_running = False
        self.stop_event = threading.Event()
        self.active_proxies = []

        self.build_ui()

    def build_ui(self):
        # Header
        self.header = ctk.CTkLabel(self, text="DS-GhostMode Free VPN & IP Changer", font=("Courier", 20, "bold"), text_color="#00FFCC")
        self.header.pack(pady=(20, 10))

        # Current IP Display Label
        self.ip_display = ctk.CTkLabel(self, text=" Current IP: Default ISP (Unmasked)", font=("Courier", 16, "bold"), text_color="#FFCC00")
        self.ip_display.pack(pady=(0, 10))

        # Controls Frame
        self.controls_frame = ctk.CTkFrame(self)
        self.controls_frame.pack(pady=10, padx=20, fill="x")

        # Interval Input
        self.interval_label = ctk.CTkLabel(self.controls_frame, text="Rotation Interval (Sec):", font=("Arial", 12))
        self.interval_label.grid(row=0, column=0, padx=10, pady=10)
        
        self.interval_entry = ctk.CTkEntry(self.controls_frame, width=80)
        self.interval_entry.insert(0, "60") # Default 60 seconds
        self.interval_entry.grid(row=0, column=1, padx=10, pady=10)

        # Buttons
        self.start_btn = ctk.CTkButton(self.controls_frame, text="▶ START TUNNEL", fg_color="green", hover_color="darkgreen", command=self.start_process)
        self.start_btn.grid(row=0, column=2, padx=10, pady=10)

        self.stop_btn = ctk.CTkButton(self.controls_frame, text="⏹ STOP / FLUSH", fg_color="red", hover_color="darkred", state="disabled", command=self.stop_process)
        self.stop_btn.grid(row=0, column=3, padx=10, pady=10)

        # Console Output Box
        self.console = ctk.CTkTextbox(self, width=560, height=300, font=("Consolas", 12), text_color="#00FF00", fg_color="black")
        self.console.pack(pady=10)
        self.console.insert("0.0", "[*] System Ready. Awaiting deployment...\n")
        self.console.configure(state="disabled")

    def log(self, message):
        """Console mein live status print karne ke liye helper function"""
        self.console.configure(state="normal")
        self.console.insert("end", f"{message}\n")
        self.console.see("end")
        self.console.configure(state="disabled")

    def start_process(self):
        try:
            interval = int(self.interval_entry.get())
            if interval < 5:
                self.log("[-] Warning: Interval too short. Setting to 5 seconds.")
                interval = 5
        except ValueError:
            self.log("[-] Error: Invalid interval. Using 60 seconds.")
            interval = 60

        self.is_running = True
        self.stop_event.clear()
        
        # Update UI States
        self.start_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal")
        self.interval_entry.configure(state="disabled")
        
        # Start the setup process in a background thread so UI doesn't freeze
        threading.Thread(target=self.background_setup, args=(interval,), daemon=True).start()

    def background_setup(self, interval):
        self.log("\n[*] Initializing Proxy Scraper...")
        raw_ips = proxy_manager.fetch_proxies()
        
        if not raw_ips:
            self.log("[-] Failed to fetch proxies. Aborting.")
            self.reset_ui()
            return
            
        self.log(f"[+] Found {len(raw_ips)} raw IPs. Validating connections...")
        self.active_proxies = proxy_manager.get_working_proxies(raw_ips, max_workers=20)
        
        if not self.active_proxies:
            self.log("[-] No working proxies found. Try again later.")
            self.reset_ui()
            return
            
        self.log(f"[+] Validation complete. {len(self.active_proxies)} exit nodes active.")
        self.log("\n[🚀] Handing over to Rotator Engine...")
        
        # Module 2 Engine ko start karna
        rotator_engine.rotation_worker(self.active_proxies, interval, self.stop_event, self.update_ui_callback)

    def update_ui_callback(self, new_ip):
        """Backend jab bhi IP change karega, wo is function ko call karega"""
        # Label ko update karna
        self.ip_display.configure(text=f" Current IP: {new_ip} (Masked)", text_color="#00FFCC")
        # Console mein live log print karna
        self.log(f"[*] IP Changed Successfully! Traffic routed through -> {new_ip}")

    def stop_process(self):
        self.log("\n[!] STOP signal received! Flushing network rules...")
        self.stop_event.set() # Yeh background rotator loop ko tod dega
        
        # Fallback flush just in case
        rotator_engine.disable_system_proxy()
        self.log("[+] VPN & IP Changer STOPPED! Original IP restored.")
        self.reset_ui()

    def reset_ui(self):
        self.is_running = False
        self.start_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled")
        self.interval_entry.configure(state="normal")
        self.ip_display.configure(text=" Current IP: Default ISP (Unmasked)", text_color="#FFCC00")

if __name__ == "__main__":
    app = VPNRotatorApp()
    app.mainloop()