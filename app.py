import tkinter as tk

# Define the questions list strictly according to the syllabus requirements
QUESTIONS = [
    {
        "category": "Java - Arrays (ICSE Class 10)",
        "question": "How do you declare and initialize a single-dimensional integer array in Java with values 1, 2, and 3?",
        "answer": "int[] arr = {1, 2, 3};"
    },
    {
        "category": "Java - String Methods (ICSE Class 10)",
        "question": "In Java, what does \"Computer\".substring(3, 7) return?",
        "answer": "\"pute\"\n\n(Returns characters from index 3 up to 6)"
    },
    {
        "category": "Java - String Methods (ICSE Class 10)",
        "question": "What is the return type of the Java string method equals()?",
        "answer": "boolean"
    },
    {
        "category": "Java - Loops (ICSE Class 10)",
        "question": "In Java, what is the difference between break and continue?",
        "answer": "break exits the loop entirely,\n\nwhile continue skips the rest of the current iteration and goes to the next."
    },
    {
        "category": "Java - Math Methods (ICSE Class 10)",
        "question": "What does Math.rint(2.5) return in Java?",
        "answer": "2.0\n\n(Rounds to the nearest even double)"
    },
    {
        "category": "Python - List Slicing (CBSE Class 12)",
        "question": "In Python, what is the output of:\nmy_list = [10, 20, 30, 40, 50]\nprint(my_list[1:4])",
        "answer": "[20, 30, 40]"
    },
    {
        "category": "Python - Dictionaries (CBSE Class 12)",
        "question": "What is the return value of my_dict.get(key, default) if the key does not exist?",
        "answer": "It returns the specified default value\n(or None if default is not specified),\ninstead of raising a KeyError."
    },
    {
        "category": "Python - File Handling (CBSE Class 12)",
        "question": "Which mode is used in Python open() to open a text file for adding content at the end without overwriting?",
        "answer": "'a'\n\n(Append mode)"
    },
    {
        "category": "Python - File Handling (CBSE Class 12)",
        "question": "In Python file operations, what is the difference between f.seek(5) and f.tell()?",
        "answer": "f.seek(5) moves the file pointer to byte offset 5.\n\nf.tell() returns the current position of the file pointer."
    },
    {
        "category": "Python - Tuples (CBSE Class 12)",
        "question": "Why are Python tuples considered immutable, and how do you write a single-element tuple?",
        "answer": "Immutability means their elements cannot be changed after creation.\n\nA single-element tuple is written with a trailing comma, e.g., (5,)."
    }
]

class FlashcardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CS Concept Flashcards")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        # Color Scheme (Premium Slate Dark Theme)
        self.BG_COLOR = "#0F172A"       # Deep slate 900
        self.CARD_BG = "#1E293B"        # Slate 800
        self.TEXT_COLOR = "#F8FAFC"     # Slate 50
        self.CAT_COLOR = "#38BDF8"      # Sky 400
        self.ANS_COLOR = "#34D399"      # Emerald 400
        self.STATUS_COLOR = "#64748B"   # Slate 500
        
        # Button Colors
        self.BTN_PRIMARY = "#3B82F6"    # Blue 500
        self.BTN_PRIMARY_ACTIVE = "#2563EB"
        self.BTN_NAV = "#475569"        # Slate 600
        self.BTN_NAV_ACTIVE = "#334155"
        
        self.root.configure(bg=self.BG_COLOR)
        
        self.current_index = 0
        self.show_answer = False
        
        # Build UI
        self.setup_ui()
        self.update_card()
        
    def setup_ui(self):
        # Outer Padding Frame
        main_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        main_frame.pack(fill="both", expand=True, padx=25, pady=20)
        
        # Category/Syllabus Label (above the card)
        self.category_label = tk.Label(
            main_frame,
            text="",
            font=("Segoe UI", 10, "bold"),
            fg=self.CAT_COLOR,
            bg=self.BG_COLOR
        )
        self.category_label.pack(pady=(0, 10))
        
        # Flashcard Container
        self.card_frame = tk.Frame(
            main_frame,
            bg=self.CARD_BG,
            highlightbackground="#334155",
            highlightthickness=1,
            bd=0
        )
        self.card_frame.pack(fill="both", expand=True, pady=(0, 20))
        
        # Label inside flashcard
        self.card_text_label = tk.Label(
            self.card_frame,
            text="",
            font=("Segoe UI", 13),
            fg=self.TEXT_COLOR,
            bg=self.CARD_BG,
            wraplength=400,
            justify="center"
        )
        # Place it with relative layout to center it perfectly
        self.card_text_label.place(relx=0.5, rely=0.5, anchor="center")
        
        # Navigation & Action Buttons Frame
        btn_frame = tk.Frame(main_frame, bg=self.BG_COLOR)
        btn_frame.pack(fill="x", pady=(0, 10))
        
        # Grid layout for buttons
        btn_frame.grid_columnconfigure(0, weight=1)
        btn_frame.grid_columnconfigure(1, weight=2)
        btn_frame.grid_columnconfigure(2, weight=1)
        
        self.btn_prev = tk.Button(
            btn_frame,
            text="◀ Prev",
            command=self.prev_card,
            bg=self.BTN_NAV,
            fg="white",
            activebackground=self.BTN_NAV_ACTIVE,
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            padx=15,
            pady=8,
            cursor="hand2"
        )
        self.btn_prev.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        
        self.btn_toggle = tk.Button(
            btn_frame,
            text="Show Answer",
            command=self.toggle_answer,
            bg=self.BTN_PRIMARY,
            fg="white",
            activebackground=self.BTN_PRIMARY_ACTIVE,
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            pady=8,
            cursor="hand2"
        )
        self.btn_toggle.grid(row=0, column=1, sticky="ew", padx=10)
        
        self.btn_next = tk.Button(
            btn_frame,
            text="Next ▶",
            command=self.next_card,
            bg=self.BTN_NAV,
            fg="white",
            activebackground=self.BTN_NAV_ACTIVE,
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            padx=15,
            pady=8,
            cursor="hand2"
        )
        self.btn_next.grid(row=0, column=2, sticky="ew", padx=(10, 0))
        
        # Status Label at the bottom
        self.status_label = tk.Label(
            main_frame,
            text="",
            font=("Segoe UI", 9),
            fg=self.STATUS_COLOR,
            bg=self.BG_COLOR
        )
        self.status_label.pack()

    def update_card(self):
        card_data = QUESTIONS[self.current_index]
        self.category_label.config(text=card_data["category"].upper())
        
        if self.show_answer:
            self.card_text_label.config(
                text=card_data["answer"],
                fg=self.ANS_COLOR,
                font=("Consolas", 12, "bold") if any(char in card_data["answer"] for char in ['[', '{', '(', "'"]) else ("Segoe UI", 13, "bold")
            )
            self.btn_toggle.config(text="Hide Answer", bg="#EF4444", activebackground="#DC2626")
        else:
            self.card_text_label.config(
                text=card_data["question"],
                fg=self.TEXT_COLOR,
                font=("Segoe UI", 13)
            )
            self.btn_toggle.config(text="Show Answer", bg=self.BTN_PRIMARY, activebackground=self.BTN_PRIMARY_ACTIVE)
            
        self.status_label.config(text=f"Card {self.current_index + 1} of {len(QUESTIONS)}")

    def toggle_answer(self):
        self.show_answer = not self.show_answer
        self.update_card()

    def next_card(self):
        self.current_index = (self.current_index + 1) % len(QUESTIONS)
        self.show_answer = False
        self.update_card()

    def prev_card(self):
        self.current_index = (self.current_index - 1) % len(QUESTIONS)
        self.show_answer = False
        self.update_card()

if __name__ == "__main__":
    root = tk.Tk()
    app = FlashcardApp(root)
    root.mainloop()
