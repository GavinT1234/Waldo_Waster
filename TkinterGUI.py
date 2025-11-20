import tkinter as tk 

window = tk.Tk()
window.title("Walddo Washer")
window.geometry("300x200")

label = tk.Label(window, text="First", font=("Arial", 16))
label.pack(pady=20)

button = tk.Button(window, text="Click me if you dare", command=lambda: label.config(text="Button Clicked!"))
button.pack(pady=10)

icon = tk.PhotoImage(file="Waldoface.png")
window.iconphoto(False, icon)

window.mainloop()

