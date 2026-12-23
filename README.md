# Smart Calculator 🧮

[![Tests](https://github.com/youssefshawat/smart-calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/youssefshawat/smart-calculator/actions/workflows/tests.yml)

A Python calculator with a **Tkinter GUI** and a terminal mode.
Expressions are evaluated safely by walking the `ast` tree — no `eval`,
so typed input can never run arbitrary code.

## Features

- GUI with buttons, keyboard support (Enter = equals, Esc = clear),
  and a history panel of previous calculations
- Supports `+ - × ÷ % ^`, parentheses, and decimals
- Safe evaluator: only numbers and arithmetic operators are allowed
- CLI mode for the terminal
- Unit tests, including a code-injection rejection test

## Run

```bash
python src/calculator.py          # GUI
python src/calculator.py --cli    # terminal
```

Tkinter ships with Python on Windows and macOS. On Linux you may need
`sudo apt install python3-tk`; without it, the app falls back to CLI mode.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Concepts practiced

Parsing with `ast`, recursion, GUI layout with Tkinter, separating the
calculation core from the interface, and defensive input handling.

---

## Author

**Youssef Shawat** (Youssef Yasser) — AI & Data Science Student @ Alexandria National University | Aspiring AI & Data Engineer

- GitHub: [@youssefshawat](https://github.com/youssefshawat)
- LinkedIn: [youssef-yasser-4310b343a](https://www.linkedin.com/in/youssef-yasser-4310b343a)
- Email: [youssefshawat0@gmail.com](mailto:youssefshawat0@gmail.com)
- WhatsApp: [+20 128 492 6787](https://wa.me/201284926787)
