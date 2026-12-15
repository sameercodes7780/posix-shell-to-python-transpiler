#!/usr/bin/env python3

# ==============================================================================
# sharpie.py
# This Python code is a POSIX Shell Transpiler
#
# Written by: Sameer Khan <sameer.khan7780@icloud.com>
# Date: 18-04-2026
# ==============================================================================

import sys
import re
import os

required_imports = set()
indent_level = 0

def main():
    if len(sys.argv) != 2:
        print("Usage: ./sharpie.py <script.sh>")
        sys.exit(1)

    filename = sys.argv[1]

    python_lines = []

    with open(filename, 'r') as file:
        for line in file:
            line = line.rstrip('\n')
            
            if line.startswith("#!"):
                continue
                
            if not line:
                python_lines.append("") 
                continue
        
            translated_line = translate_line(line)

            if translated_line:
                spaces = "    " * indent_level
                indented_line = spaces + translated_line
                python_lines.append(indented_line) 

    print("#!/usr/bin/python3 -u\n")
    
    if required_imports:
        imports_str = ", ".join(sorted(required_imports))
        print(f"import {imports_str}\n")
        
    for py_line in python_lines:
        print(py_line)

# This function aids in translating inputted shell code into a Python output.
# It essentially acts like a traffic controller for each subset's functions
def translate_line(line):
    global indent_level
# ==============================================================================
# Subset 0 functions
# ==============================================================================
    comment_part = ""
    if "#" in line:
        parts = line.split("#", 1)
        code_part = parts[0].strip()   
        comment_part = " #" + parts[1]      
    else:
        code_part = line.strip()               
        
    translated_code = ""
    
    if code_part == "echo":
        translated_code = "print()"

    elif code_part.startswith("echo "):
        translated_code = translate_echo(code_part)
        
    elif "=" in code_part:
        translated_code = translate_equal(code_part)
    
# ==============================================================================
# Subset 1 functions
# ==============================================================================
    elif code_part.startswith("for"):
        translated_code = translate_for(code_part)

    elif code_part == "do":
        indent_level += 1
        return ""

    elif code_part == "done":
        indent_level -= 1
        return ""

    elif code_part.startswith("exit"):
        translated_code = translate_exit(code_part)

    elif code_part.startswith("cd "):
        translated_code = translate_cd(code_part)

    elif code_part.startswith("read "):
        translated_code = translate_read(code_part)

    elif code_part:
        translated_code = translate_external(code_part)            

    if translated_code and comment_part:
        return f"{translated_code}{comment_part}"
    elif comment_part:
        return comment_part.strip() 
    else:
        return translated_code
    

# ==============================================================================
# Subset 0 helper functions (and a bit of subset 2)
# ==============================================================================

# this function attempts to replicate the "ECHO" command in shell along with 
# any other command within the "ECHo" command
def translate_echo(line):
    content = line[5:]
    words = content.split()
    joined_content = " ".join(words)

    if "$" in joined_content:
        formatted_content = translate_dollarsign(joined_content)
        return f'print(f"{formatted_content}")'

    return f'print("{joined_content}")'

# this function attempts to replicate the "=" command in shell
# along with any other command within the "=" command
def translate_equal(line):
    section = line.split("=", 1)

    variable = section[0]
    value = section[1]

    if "$" in value:
        formatted_value = translate_dollarsign(value)
        return f'{variable} = f"{formatted_value}"'

    return f'{variable} = "{value}"'

# this function attempts to replicate the "$" command in shell along with 
# the command line argument function
def translate_dollarsign(line):
    global required_imports
    
    if re.search(r'\$[0-9]|\${[0-9]+}', line):
        required_imports.add("sys")

    line = re.sub(r'\$([a-zA-Z_]\w*)', r'{\1}', line)
    line = re.sub(r'\${([a-zA-Z_]\w*)}', r'{\1}', line)
    line = re.sub(r'\$([0-9])', r'{sys.argv[\1]}', line)
    line = re.sub(r'\${([0-9]+)}', r'{sys.argv[\1]}', line)

    return line

# ==============================================================================
# Subset 1 helper functions
# ==============================================================================

# this function attempts to replicate the "FOR" command in shell
def translate_for(line):
    parts = line.split()
    loop_variable = parts[1]
    items = parts[3:]        
    python_items = []

    for item in items:
        python_items.append(f'"{item}"')
    list_contents = ", ".join(python_items)

    return f'for {loop_variable} in [{list_contents}]:'

# this function attempt to replicates the "EXIT" command in shell
def translate_exit(line):
    global required_imports
    required_imports.add("sys")

    line = line.strip()
    exit_code = line[5:]

    return f'sys.exit({exit_code})'

# this function attempt to replicates the "CD" command in shell
def translate_cd(line):
    global required_imports
    required_imports.add("os")
    
    line = line.strip()
    directory = line[3:].strip()
    
    return f'os.chdir("{directory}")'

# this function attempt to replicates the "READ" command in shell
def translate_read(line):
    line = line.strip()
    inputted = line[5:].strip()
    
    return f'{inputted} = input()'

# this function attempt to replicates any external commands that are not 
# builtin, keywords or other shell syntax
def translate_external(line):
    global required_imports
    required_imports.add("subprocess")

    words = line.split()
    python_args = []

    for word in words:
        if "$" in word:
            formatted_word = translate_dollarsign(word)
            python_args.append(f'f"{formatted_word}"')
        else:
            python_args.append(f'"{word}"')
            
    args_str = ", ".join(python_args)
    
    return f'subprocess.run([{args_str}])'

# ==============================================================================
# Main function
# ==============================================================================
if __name__ == '__main__':
    main()
