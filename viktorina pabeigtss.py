import tkinter as tk
from tkinter import font as tkfont
import random


BG_DARK = "#0f0f0f"
BG_CARD = "#1a1a1a"
BG_CORRECT = "#1a2e1a"
BG_WRONG = "#2e1a1a"
COLOR_YELLOW = "#f5c518"
COLOR_GREEN = "#4caf50"
COLOR_RED = "#e53935"
COLOR_BLUE = "#2196f3"
COLOR_WHITE = "#f0f0f0"
COLOR_GRAY = "#888888"
COLOR_DARK_GRAY = "#2a2a2a"

QUESTIONS = [
    {
        "question": "Kura ir Latvijas galvaspilsēta?",
        "options": ["Rīga", "Tallina", "Viļņa", "Helsinki"],
        "answer": 0
    },
    {
        "question": "Cik planētu ir Saules sistēmā?",
        "options": ["7", "8", "9", "10"],
        "answer": 1
    },
    {
        "question": "Kādā gadā Latvija ieguva neatkarību no PSRS?",
        "options": ["1989", "1990", "1991", "1992"],
        "answer": 2
    },
    {
        "question": "Kura ir lielākā valsts pasaulē pēc platības?",
        "options": ["Ķīna", "ASV", "Kanāda", "Krievija"],
        "answer": 3
    },
    {
        "question": "Ko apzīmē saīsinājums HTML?",
        "options": [
            "HyperText Markup Language",
            "HighText Machine Language",
            "HyperText and links",
            "Home Tool Markup Language"
        ],
        "answer": 0
    },
    {
        "question": "Kurš izgudrojis telefonu?",
        "options": ["Tomass Edisons", "Nikolajs Tesla", "Aleksandrs Bells", "Guljermo Markoni"],
        "answer": 2
    },
    {
        "question": "Cik sekundes ir vienā minūtē?",
        "options": ["30", "100", "60", "120"],
        "answer": 2
    },
    {
        "question": "Kura ir dziļākā vieta okeānā?",
        "options": ["Bermuda trijstūris", "Marianas ieplakas", "Atlantijas vidusgrēda", "Sarkanā jūra"],
        "answer": 1
    },
    {
        "question": "Kura programmēšanas valoda tika izmantota šīs spēles izveidei?",
        "options": ["Java", "C++", "JavaScript", "Python"],
        "answer": 3
    },
    {
        "question": "Cik ir 2 pakāpē 10?",
        "options": ["512", "1024", "2048", "256"],
        "answer": 1
    }
]

TIMER_SECONDS = 15
POINTS_PER_CORRECT = 10
ANSWER_LABELS = ["A", "B", "C", "D"]



class QuizApp:

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Viktorīnas Spēle")
        self.root.geometry("700x550")
        self.root.configure(bg=BG_DARK)
        self.root.resizable(False, False)

        self.player_name: str = ""
        self.questions: list = []
        self.current_index: int = 0
        self.score: int = 0
        self.correct_count: int = 0
        self.wrong_count: int = 0
        self.timeout_count: int = 0
        self.timer_id = None
        self.time_left: int = TIMER_SECONDS
        self.answered: bool = False

        self._setup_fonts()
        self._show_start_screen()

    def _setup_fonts(self) -> None:
        self.font_title = tkfont.Font(family="Courier", size=22, weight="bold")
        self.font_subtitle = tkfont.Font(family="Courier", size=11)
        self.font_label = tkfont.Font(family="Courier", size=10)
        self.font_btn = tkfont.Font(family="Courier", size=11, weight="bold")
        self.font_question = tkfont.Font(family="Courier", size=13, weight="bold")
        self.font_answer = tkfont.Font(family="Courier", size=11)
        self.font_score = tkfont.Font(family="Courier", size=36, weight="bold")
        self.font_small = tkfont.Font(family="Courier", size=9)

    def _clear_screen(self) -> None:
        self._stop_timer()
        for widget in self.root.winfo_children():
            widget.destroy()

    def _show_start_screen(self) -> None:
        self._clear_screen()

        
        tk.Label(
            self.root, text=" VIKTORĪNA ",
            bg=BG_DARK, fg=COLOR_YELLOW,
            font=self.font_title
        ).pack(pady=(50, 5))

        tk.Label(
            self.root,
            text="Pārbaudi savas zināšanas!",
            bg=BG_DARK, fg=COLOR_GRAY,
            font=self.font_subtitle
        ).pack(pady=(0, 40))

       
        card = tk.Frame(self.root, bg=BG_CARD, padx=30, pady=25)
        card.pack(padx=80, fill="x")

        tk.Label(
            card, text="TAVS VĀRDS",
            bg=BG_CARD, fg=COLOR_GRAY,
            font=self.font_small
        ).pack(anchor="w")

        self.name_entry = tk.Entry(
            card,
            font=self.font_answer,
            bg=COLOR_DARK_GRAY,
            fg=COLOR_WHITE,
            insertbackground=COLOR_WHITE,
            relief="flat",
            bd=0
        )
        self.name_entry.pack(fill="x", ipady=8, pady=(4, 0))
        self.name_entry.focus()

        
        self.error_label = tk.Label(
            self.root, text="",
            bg=BG_DARK, fg=COLOR_RED,
            font=self.font_small
        )
        self.error_label.pack(pady=(8, 0))

        
        tk.Label(
            self.root,
            text=f"{len(QUESTIONS)} jautājumi  •  {TIMER_SECONDS}s katram  •  {POINTS_PER_CORRECT}p par pareizu atbildi",
            bg=BG_DARK, fg=COLOR_GRAY,
            font=self.font_small
        ).pack(pady=(20, 20))

        
        start_btn = tk.Button(
            self.root,
            text="SĀKT SPĒLI →",
            font=self.font_btn,
            bg=COLOR_YELLOW,
            fg=BG_DARK,
            activebackground="#d4a800",
            activeforeground=BG_DARK,
            relief="flat",
            cursor="hand2",
            command=self._validate_and_start
        )
        start_btn.pack(ipadx=30, ipady=10)

        
        self.root.bind("<Return>", lambda e: self._validate_and_start())

    def _validate_and_start(self) -> None:
        name = self.name_entry.get().strip()

        
        if not name:
            self.error_label.config(text="⚠ Lūdzu ievadiet savu vārdu!")
            self.name_entry.focus()
            return

        if len(name) < 2:
            self.error_label.config(text="⚠ Vārdam jābūt vismaz 2 simboli!")
            self.name_entry.focus()
            return

        if len(name) > 30:
            self.error_label.config(text="⚠ Vārds pārāk garš (maks. 30 simboli)!")
            self.name_entry.focus()
            return

        
        self.player_name = name
        self._start_game()

    
    def _start_game(self) -> None:
        self.questions = random.sample(QUESTIONS, len(QUESTIONS))
        self.current_index = 0
        self.score = 0
        self.correct_count = 0
        self.wrong_count = 0
        self.timeout_count = 0
        self._show_question()

    
    def _show_question(self) -> None:
        self._clear_screen()
        self.answered = False

        question_data = self.questions[self.current_index]
        total = len(self.questions)
        current_num = self.current_index + 1

      
        top_bar = tk.Frame(self.root, bg=BG_DARK)
        top_bar.pack(fill="x", padx=24, pady=(16, 0))

        tk.Label(
            top_bar,
            text=f"Jautājums {current_num} / {total}",
            bg=BG_DARK, fg=COLOR_GRAY,
            font=self.font_small
        ).pack(side="left")

        tk.Label(
            top_bar,
            text=f" {self.score} punkti",
            bg=BG_DARK, fg=COLOR_YELLOW,
            font=self.font_small
        ).pack(side="right")

       
        progress_frame = tk.Frame(self.root, bg=BG_DARK)
        progress_frame.pack(fill="x", padx=24, pady=(6, 0))

        progress_canvas = tk.Canvas(
            progress_frame, bg=COLOR_DARK_GRAY,
            height=6, highlightthickness=0
        )
        progress_canvas.pack(fill="x")
        progress_canvas.update()
        bar_width = progress_canvas.winfo_width()
        fill_width = int(bar_width * (current_num / total))
        progress_canvas.create_rectangle(
            0, 0, fill_width, 6,
            fill=COLOR_YELLOW, outline=""
        )

        
        timer_frame = tk.Frame(self.root, bg=BG_DARK)
        timer_frame.pack(fill="x", padx=24, pady=(10, 0))

        tk.Label(
            timer_frame, text="⏱",
            bg=BG_DARK, fg=COLOR_GRAY,
            font=self.font_small
        ).pack(side="left")

        self.timer_canvas = tk.Canvas(
            timer_frame, bg=COLOR_DARK_GRAY,
            height=8, highlightthickness=0
        )
        self.timer_canvas.pack(side="left", fill="x", expand=True, padx=(6, 6))

        self.timer_label = tk.Label(
            timer_frame,
            text=f"{TIMER_SECONDS}s",
            bg=BG_DARK, fg=COLOR_GRAY,
            font=self.font_small, width=4
        )
        self.timer_label.pack(side="left")

      
        question_card = tk.Frame(self.root, bg=BG_CARD, padx=20, pady=16)
        question_card.pack(fill="x", padx=24, pady=(12, 0))

        tk.Label(
            question_card,
            text=question_data["question"],
            bg=BG_CARD, fg=COLOR_WHITE,
            font=self.font_question,
            wraplength=600,
            justify="left"
        ).pack(anchor="w")

       
        answers_frame = tk.Frame(self.root, bg=BG_DARK)
        answers_frame.pack(fill="x", padx=24, pady=(14, 0))

        self.answer_buttons = []
        options = question_data["options"]

        for i, option_text in enumerate(options):
            btn_frame = tk.Frame(answers_frame, bg=BG_CARD, cursor="hand2")
            btn_frame.pack(fill="x", pady=4)

            letter_label = tk.Label(
                btn_frame,
                text=ANSWER_LABELS[i],
                bg=COLOR_DARK_GRAY,
                fg=COLOR_GRAY,
                font=self.font_btn,
                width=3,
                pady=10,
                cursor="hand2"
            )
            letter_label.pack(side="left")

            
            btn = tk.Label(
                btn_frame,
                text=f"  {option_text}",
                font=self.font_answer,
                bg=BG_CARD,
                fg=COLOR_WHITE,
                relief="flat",
                cursor="hand2",
                anchor="w",
                padx=4,
                pady=8
            )
            btn.pack(side="left", fill="x", expand=True)

            
            handler = lambda e, idx=i: self._check_answer(idx)
            btn_frame.bind("<Button-1>", handler)
            letter_label.bind("<Button-1>", handler)
            btn.bind("<Button-1>", handler)

            
            def on_enter(e, f=btn_frame, b=btn):
                if not self.answered:
                    f.config(bg="#252525")
                    b.config(bg="#252525")

            def on_leave(e, f=btn_frame, b=btn):
                if not self.answered:
                    f.config(bg=BG_CARD)
                    b.config(bg=BG_CARD)

            btn_frame.bind("<Enter>", on_enter)
            btn_frame.bind("<Leave>", on_leave)
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)

            self.answer_buttons.append((btn_frame, letter_label, btn))

        
        self.status_label = tk.Label(
            self.root, text="",
            bg=BG_DARK, fg=COLOR_GREEN,
            font=self.font_label,
            wraplength=640
        )
        self.status_label.pack(pady=(10, 0))

        
        self.time_left = TIMER_SECONDS
        self._update_timer()

   
    def _update_timer(self) -> None:
        if self.answered:
            return

       
        self.timer_label.config(text=f"{self.time_left}s")

  
        self.timer_canvas.update()
        canvas_width = self.timer_canvas.winfo_width()
        self.timer_canvas.delete("all")
        ratio = self.time_left / TIMER_SECONDS
        fill_w = int(canvas_width * ratio)

        if ratio > 0.6:
            bar_color = COLOR_GREEN
        elif ratio > 0.3:
            bar_color = COLOR_YELLOW
        else:
            bar_color = COLOR_RED

        self.timer_canvas.config(bg=COLOR_DARK_GRAY)
        if fill_w > 0:
            self.timer_canvas.create_rectangle(
                0, 0, fill_w, 8,
                fill=bar_color, outline=""
            )

        if self.time_left <= 0:
            self._handle_timeout()
            return

        self.time_left -= 1
        self.timer_id = self.root.after(1000, self._update_timer)

    def _stop_timer(self) -> None:
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

    def _handle_timeout(self) -> None:
        self.answered = True
        self.timeout_count += 1
        correct_idx = self.questions[self.current_index]["answer"]

        self._highlight_answer(correct_idx, player_choice=None)

        self.timer_label.config(text="0s", fg=COLOR_RED)
        self.status_label.config(
            text="Laiks beidzies! +0 punkti",
            fg=COLOR_RED
        )
        self._show_next_button()

    
    def _check_answer(self, chosen_index: int) -> None:
        if self.answered:
            return

        self.answered = True
        self._stop_timer()

        correct_index = self.questions[self.current_index]["answer"]

        if chosen_index == correct_index:
            self.score += POINTS_PER_CORRECT
            self.correct_count += 1
            self.status_label.config(
                text=f" Pareizi! +{POINTS_PER_CORRECT} punkti",
                fg=COLOR_GREEN
            )
        else:
            self.wrong_count += 1
            self.status_label.config(
                text="Nepareizi! +0 punkti",
                fg=COLOR_RED
            )

        self._highlight_answer(correct_index, player_choice=chosen_index)
        self._show_next_button()

    def _highlight_answer(self, correct_idx: int, player_choice) -> None:
        for i, (btn_frame, letter_label, btn) in enumerate(self.answer_buttons):
            btn_frame.config(cursor="arrow")
            btn.config(cursor="arrow")
            letter_label.config(cursor="arrow")

            if i == correct_idx:
                btn_frame.config(bg=BG_CORRECT)
                letter_label.config(bg=COLOR_GREEN, fg=COLOR_WHITE)
                btn.config(bg=BG_CORRECT, fg=COLOR_GREEN)
            elif i == player_choice:
                btn_frame.config(bg=BG_WRONG)
                letter_label.config(bg=COLOR_RED, fg=COLOR_WHITE)
                btn.config(bg=BG_WRONG, fg=COLOR_RED)
            else:
                btn_frame.config(bg=BG_CARD)
                letter_label.config(bg=COLOR_DARK_GRAY, fg="#555555")
                btn.config(bg=BG_CARD, fg="#555555")

    def _show_next_button(self) -> None:
        is_last = (self.current_index >= len(self.questions) - 1)
        btn_text = "REZULTĀTI →" if is_last else "NĀKAMAIS →"
        btn_command = self._show_results if is_last else self._next_question

        tk.Button(
            self.root,
            text=btn_text,
            font=self.font_btn,
            bg=COLOR_YELLOW,
            fg=BG_DARK,
            activebackground="#d4a800",
            activeforeground=BG_DARK,
            relief="flat",
            cursor="hand2",
            command=btn_command
        ).pack(pady=(8, 0), ipadx=20, ipady=8)

    def _next_question(self) -> None:
        self.current_index += 1
        self._show_question()

    
    def _show_results(self) -> None:
        self._clear_screen()

        max_score = len(self.questions) * POINTS_PER_CORRECT
        percentage = int((self.score / max_score) * 100) if max_score > 0 else 0

        
        if percentage >= 80:
            verdict = "Izcili!"
            verdict_color = COLOR_GREEN
        elif percentage >= 60:
            verdict = "Labi!"
            verdict_color = COLOR_YELLOW
        elif percentage >= 40:
            verdict = "Turpini mācīties!"
            verdict_color = COLOR_YELLOW
        else:
            verdict = "Mēģini vēlreiz!"
            verdict_color = COLOR_RED

        
        tk.Label(
            self.root,
            text=f"Rezultāti — {self.player_name}",
            bg=BG_DARK, fg=COLOR_YELLOW,
            font=self.font_title
        ).pack(pady=(30, 0))

        
        tk.Label(
            self.root,
            text=f"{self.score}",
            bg=BG_DARK, fg=COLOR_WHITE,
            font=self.font_score
        ).pack(pady=(10, 0))

        tk.Label(
            self.root,
            text=f"no {max_score} punktiem ({percentage}%)",
            bg=BG_DARK, fg=COLOR_GRAY,
            font=self.font_subtitle
        ).pack()

        tk.Label(
            self.root,
            text=verdict,
            bg=BG_DARK, fg=verdict_color,
            font=self.font_subtitle
        ).pack(pady=(6, 16))

        
        stats_card = tk.Frame(self.root, bg=BG_CARD, padx=24, pady=16)
        stats_card.pack(padx=80, fill="x")

        stats = [
            ("Pareizi", self.correct_count, COLOR_GREEN),
            ("Nepareizi", self.wrong_count, COLOR_RED),
            ("Laiks beidzies", self.timeout_count, COLOR_BLUE),
        ]

        for label_text, value, color in stats:
            row = tk.Frame(stats_card, bg=BG_CARD)
            row.pack(fill="x", pady=3)
            tk.Label(
                row, text=label_text,
                bg=BG_CARD, fg=COLOR_GRAY,
                font=self.font_label
            ).pack(side="left")
            tk.Label(
                row, text=str(value),
                bg=BG_CARD, fg=color,
                font=self.font_btn
            ).pack(side="right")

        
        btn_frame = tk.Frame(self.root, bg=BG_DARK)
        btn_frame.pack(pady=20)

        tk.Button(
            btn_frame,
            text="VĒLREIZ →",
            font=self.font_btn,
            bg=COLOR_YELLOW,
            fg=BG_DARK,
            activebackground="#d4a800",
            activeforeground=BG_DARK,
            relief="flat",
            cursor="hand2",
            command=self._start_game
        ).pack(side="left", ipadx=20, ipady=10, padx=(0, 10))

        tk.Button(
            btn_frame,
            text="IZIET",
            font=self.font_btn,
            bg=COLOR_DARK_GRAY,
            fg=COLOR_GRAY,
            activebackground="#333",
            activeforeground=COLOR_WHITE,
            relief="flat",
            cursor="hand2",
            command=self.root.quit
        ).pack(side="left", ipadx=20, ipady=10)



def main() -> None:
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
