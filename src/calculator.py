"""Smart Calculator: GUI with Tkinter, CLI fallback.

Run:  python src/calculator.py          (opens the GUI)
      python src/calculator.py --cli    (terminal mode)
"""
from __future__ import annotations

import sys

from calculator_core import calculate, format_result


def run_cli() -> None:
    print("Smart Calculator (type 'quit' to exit)")
    print("Example: (3 + 4) * 2 ** 3")
    while True:
        expression = input("> ").strip()
        if expression.lower() in {"quit", "exit"}:
            break
        try:
            print("=", format_result(calculate(expression)))
        except (ValueError, ZeroDivisionError) as error:
            print("Error:", error if str(error) else "division by zero")


def run_gui() -> None:
    import tkinter as tk

    root = tk.Tk()
    root.title("Smart Calculator")
    root.resizable(False, False)

    display = tk.Entry(root, font=("Arial", 20), justify="right", bd=10)
    display.grid(row=0, column=0, columnspan=4, sticky="nsew")
    history = tk.Listbox(root, height=5, font=("Arial", 11))
    history.grid(row=1, column=0, columnspan=4, sticky="nsew")

    def press(key: str) -> None:
        if key == "C":
            display.delete(0, tk.END)
        elif key == "⌫":
            display.delete(len(display.get()) - 1, tk.END)
        elif key == "=":
            expression = display.get()
            try:
                result = format_result(calculate(expression))
            except (ValueError, ZeroDivisionError):
                result = "Error"
            history.insert(0, f"{expression} = {result}")
            display.delete(0, tk.END)
            display.insert(0, result)
        else:
            display.insert(tk.END, key)

    buttons = [
        ["C", "(", ")", "⌫"],
        ["7", "8", "9", "÷"],
        ["4", "5", "6", "×"],
        ["1", "2", "3", "-"],
        ["0", ".", "%", "+"],
        ["^", "=", "", ""],
    ]
    for r, row in enumerate(buttons, start=2):
        for c, label in enumerate(row):
            if not label:
                continue
            span = 3 if label == "=" else 1
            tk.Button(
                root, text=label, font=("Arial", 16), width=5, height=2,
                command=lambda key=label: press(key),
            ).grid(row=r, column=c, columnspan=span, sticky="nsew")

    root.bind("<Return>", lambda _event: press("="))
    root.bind("<Escape>", lambda _event: press("C"))
    display.focus_set()
    root.mainloop()


if __name__ == "__main__":
    if "--cli" in sys.argv:
        run_cli()
    else:
        try:
            run_gui()
        except Exception:
            print("GUI not available, starting CLI mode instead.")
            run_cli()
