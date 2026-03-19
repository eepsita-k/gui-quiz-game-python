import tkinter as tk

# Questions
questions = [
    ("What does CPU stand for?", "central processing unit"),
    ("What does RAM stand for?", "random access memory"),
    ("What does HTML stand for?", "hyper text markup language")
]

index = 0
score = 0

def check_answer():
    global index, score
    
    user_answer = entry.get().lower().strip()
    
    if user_answer == questions[index][1]:
        score += 1
    
    index += 1
    entry.delete(0, tk.END)
    
    if index < len(questions):
        question_label.config(text=questions[index][0])
    else:
        question_label.config(text="🎉 Quiz Completed!")
        result_label.config(text=f"Score: {score}/{len(questions)}")

# Window
root = tk.Tk()
root.title("Quiz Game")
root.geometry("400x300")
root.configure(bg="#1e1e2f")

# Title
title = tk.Label(root, text="Quiz Game", font=("Arial", 18, "bold"), bg="#1e1e2f", fg="white")
title.pack(pady=10)

# Question
question_label = tk.Label(root, text=questions[index][0], font=("Arial", 12), 
         wraplength=300, bg="#1e1e2f", fg="white")
question_label.pack(pady=15)

# Entry
entry = tk.Entry(root, font=("Arial", 12), justify="center")
entry.pack(pady=5)

# Button
submit_btn = tk.Button(root, text="Next", command=check_answer,
          bg="#4CAF50", fg="white", font=("Arial", 10, "bold"),
          width=10)
submit_btn.pack(pady=15)

# Result
result_label = tk.Label(root, text="", font=("Arial", 12), bg="#1e1e2f", fg="yellow")
result_label.pack()

# Run
root.mainloop()