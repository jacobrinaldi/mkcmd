#!/usr/bin/env python3
#!/usr/bin/env python3
#This folder is for tests
# This file is for tests affecting main.py
#DO NOT TOUCH VERY BROKEN

import os
import time as t

print("this program will ask for sudo access this is to move it into usr/local/bin")
print("to make sure this works add usr/local/bin to your paths")
print("if you're on a non-intel based mac you may have to run:")
print("sudo mkdir -p /usr/local/bin")
print("this program will run in 5 seconds")

t.sleep(5)

fileName = input("name WITHOUT file extension ")
lang = input("What language did you code your program in? ")
dir = input("What is the path to your project? ")
commandName = input("What do you want to name your command ")
shebangpresent = input("Do you have a shebang line at the top? (if not thats fine theres no need to add it")



email = "jacob.a.rinaldi@gmail.com"

validLang = [
    "python",
    "javascript",
    "bash",
    "ruby",
    "lua",
]

def installShebang():
    print("adding a shebang line to your code")
    t.sleep(1.25)
    with open(f"{dir}/{fileName}.{exetension}", "+r") as file:
        color_content = file.read()
        file.seek(0)
        file.write(f"#!/usr/bin/env {shebang}\n" + color_content)
    t.sleep(1.5)
    os.chdir(dir)
    os.system(f"mv {fileName}.{exetension} {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.{exetension}")
    os.system(f"echo your command is done! run it with {commandName}")


def install():
    os.chdir(dir)
    os.system(f"mv {fileName}.{exetension} {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.{exetension}")
    os.system(f"echo your command is done! run it with {commandName}")

def main():
    if lang in validLang():
        if shebangpresent == "no":
            if lang == "python":
                shebang = "python 3"
                exetension = "py"
                installShebang()
            if lang == "javascript":
                shebang = "node"
                exetension = "js"
                installShebang()
            if lang == "bash":
                shebang = "bash"
                exetension = "sh"
                installShebang()
            if lang == "ruby":
                shebang = "ruby"
                exetension = "rb"
                installShebang()
            if lang == "lua":
                shebang == "lua"
                exetension = "lua"
                install()
        else:
            if lang == "python":
                exetension = "py"
                install()
            if lang == "javascript":
                exetension = "js"
                install()
            if lang == "bash":
                exetension = "sh"
                install()
            if lang == "ruby":
                exetension = "rb"
                install()
            if lang == "lua":
                exetension = "lua"
                install()
