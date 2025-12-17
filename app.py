import tkinter as tk
import speech_recognition as sr
import pyttsx3
import os
import shutil
import threading
import string
import webbrowser
from AppOpener import open as app_open

# --- CONFIGURATION ---
BG_COLOR = "#1e1e1e"
TEXT_COLOR = "#00ff00"
ACCENT_COLOR = "#ffffff"

class MiniVoiceWidget:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Assistant")
        self.root.geometry("400x150")
        self.root.attributes('-topmost', True)
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        # UI Elements
        self.status_canvas = tk.Canvas(root, width=30, height=30, bg=BG_COLOR, highlightthickness=0)
        self.status_canvas.place(x=10, y=10)
        self.circle = self.status_canvas.create_oval(5, 5, 25, 25, fill="grey", outline="")

        self.status_label = tk.Label(root, text="INITIALIZING", font=("Segoe UI", 10, "bold"), fg="grey", bg=BG_COLOR)
        self.status_label.place(x=50, y=12)

        self.main_label = tk.Label(root, text="Waiting...", font=("Segoe UI", 11), fg=ACCENT_COLOR, bg=BG_COLOR, wraplength=380, justify="left")
        self.main_label.place(x=10, y=50)

        # Audio Engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 160)

        # Threading
        self.is_listening = True
        self.listen_thread = threading.Thread(target=self.main_loop)
        self.listen_thread.daemon = True
        self.listen_thread.start()

    # --- UI UPDATERS ---
    def set_status(self, text, color):
        self.status_label.config(text=text, fg=color)
        self.status_canvas.itemconfig(self.circle, fill=color)

    def set_text(self, text):
        self.main_label.config(text=text)

    # --- VOICE I/O ---
    def speak(self, text):
        self.set_status("SPEAKING", "#33ccff")
        self.set_text(text)
        self.engine.say(text)
        self.engine.runAndWait()

    def take_command(self, timeout_duration=5):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            self.set_status("LISTENING", TEXT_COLOR)
            r.pause_threshold = 1
            r.adjust_for_ambient_noise(source)
            try:
                audio = r.listen(source, timeout=timeout_duration, phrase_time_limit=10)
                self.set_status("THINKING", "#ffcc00")
                query = r.recognize_google(audio, language='en-in')
                self.set_text(f"You: {query}")
                return query.lower()
            except:
                return "none"

    # --- DEEP SYSTEM SEARCH ---
    def deep_search_and_delete(self, target_name):
        self.speak(f"Scanning system for {target_name}...")
        found_path = None
        user_path = os.path.expanduser("~")
        
        # 1. Check Common Locations (Fast)
        priority_dirs = [
            os.path.join(user_path, "Desktop"),
            os.path.join(user_path, "Documents"),
            os.path.join(user_path, "Downloads")
        ]
        for p_dir in priority_dirs:
            potential_path = os.path.join(p_dir, target_name)
            if os.path.exists(potential_path):
                found_path = potential_path
                break
        
        # 2. Check All Drives (Deep)
        if not found_path:
            available_drives = ['%s:\\' % d for d in string.ascii_uppercase if os.path.exists('%s:\\' % d)]
            stop_search = False
            for drive in available_drives:
                if stop_search: break
                for root, dirs, files in os.walk(drive, topdown=True):
                    dirs[:] = [d for d in dirs if d not in ["Windows", "Program Files", "Program Files (x86)", "AppData", "$Recycle.Bin"]]
                    if target_name in dirs or target_name in files:
                        found_path = os.path.join(root, target_name)
                        stop_search = True
                        break
        
        if found_path:
            self.speak(f"Found at {found_path}")
            self.speak("Say YES to delete.")
            
            confirmation = "none"
            attempts = 0
            while confirmation == "none" and attempts < 2:
                confirmation = self.take_command(timeout_duration=8)
                attempts += 1
            
            if "yes" in confirmation or "delete" in confirmation:
                try:
                    if os.path.isfile(found_path):
                        os.remove(found_path)
                    else:
                        shutil.rmtree(found_path)
                    self.speak("Deleted successfully.")
                except:
                    self.speak("Permission denied.")
            else:
                self.speak("Deletion cancelled.")
        else:
            self.speak(f"Could not find {target_name}.")

    # --- DYNAMIC COMMAND PROCESSOR ---
    def process_command(self, query):
        
        # 1. POWER CONTROLS (NEW FEATURE)
        if "shutdown" in query:
            self.speak("Shutting down the system in 5 seconds.")
            # /s = shutdown, /t 5 = wait 5 seconds
            os.system("shutdown /s /t 5")
            self.root.quit()

        elif "restart" in query:
            self.speak("Restarting the system in 5 seconds.")
            # /r = restart, /t 5 = wait 5 seconds
            os.system("shutdown /r /t 5")
            self.root.quit()

        elif "sleep" in query:
            self.speak("Putting system to sleep.")
            # This command triggers standard Windows sleep/hibernate
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

        # 2. EXPLICIT SEARCH
        elif "search for" in query:
            search_term = query.split("search for")[1].strip()
            self.speak(f"Searching Google for {search_term}")
            webbrowser.open(f"https://www.google.com/search?q={search_term}")
            return

        # 3. DYNAMIC OPENING
        elif "open" in query:
            raw_target = query.replace("open", "").strip()
            
            is_website_request = False
            if "web" in raw_target or "site" in raw_target or "com" in raw_target:
                is_website_request = True
                target_name = raw_target.replace("web", "").replace("site", "").replace("browser", "").strip()
            else:
                target_name = raw_target

            if is_website_request:
                url = f"https://www.{target_name.replace(' ', '')}.com"
                self.speak(f"Opening {target_name} website")
                webbrowser.open(url)
                return

            if "file manager" in target_name or "explorer" in target_name:
                self.speak("Opening Explorer")
                os.startfile("explorer.exe")
                return

            try:
                app_open(target_name, match_closest=True, output=False)
                self.speak(f"Opening {target_name}")
            except:
                self.speak(f"App not found, trying website for {target_name}")
                url = f"https://www.{target_name.replace(' ', '')}.com"
                webbrowser.open(url)

        # 4. DELETE
        elif "delete" in query:
            target = query.replace("delete", "").replace("folder", "").replace("file", "").strip()
            if target:
                t = threading.Thread(target=self.deep_search_and_delete, args=(target,))
                t.start()
            else:
                self.speak("What should I delete?")

        # 5. PLAY
        elif "play" in query:
            game = query.split("play")[-1].strip()
            self.speak(f"Starting {game}")
            app_open(game, match_closest=True, output=False)
        
        elif "exit" in query or "quit" in query:
            self.speak("Goodbye.")
            self.root.quit()

    def main_loop(self):
        self.speak("Dynamic Assistant Ready.")
        while True:
            query = self.take_command()
            if query != "none":
                commands = query.split(" and ")
                for cmd in commands:
                    self.process_command(cmd.strip())

if __name__ == "__main__":
    root = tk.Tk()
    app = MiniVoiceWidget(root)
    root.mainloop()