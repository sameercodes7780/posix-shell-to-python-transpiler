# Sharpie — POSIX Shell to Python Transpiler

A lightweight source-to-source compiler (transpiler) written in Python that translates POSIX shell scripts into standalone, executable Python 3 scripts.

## Features
* **Variable & Argument Interpolation:** Translates shell variable assignments (`VAR=value`), parameter expansion (`$VAR`, `${VAR}`), and positional command-line arguments (`$1`, `${2}`) into Python f-strings and `sys.argv` lookups.
* **Control Flow & Indentation Tracking:** Converts `for ... do ... done` loops into Python `for` loops with automatic block-level indentation management.
* **Built-in & External Command Mapping:** Maps shell built-ins (`echo`, `cd`, `read`, `exit`) to native Python equivalents (`print()`, `os.chdir()`, `input()`, `sys.exit()`) and routes external commands through `subprocess.run()`.
* **Dynamic Import Resolution:** Automatically tracks and injects only the required standard library imports (`sys`, `os`, `subprocess`) at the top of the generated file.

## Project Structure
```text
posix-shell-to-python-transpiler/
├── sharpie.py          # Core transpiler script
├── project-demo/       # Sample .sh scripts for testing and demonstration
└── README.md
```
## Usage
Make the script executable or run it directly with Python 3:

```bash
python3 sharpie.py input_script.sh > output_script.py
chmod +x output_script.py
./output_script.py
```

## Demo
Sample POSIX shell scripts (`demo00.sh` – `demo04.sh`) are included in the `project-demo/` folder to test and demonstrate the transpiler:

```bash
python3 sharpie.py project-demo/demo00.sh > output.py
python3 output.py
```