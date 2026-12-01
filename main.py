#!/usr/bin/env python3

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
shebang = input("Do you have a shebang line at the top? (if not thats fine theres no need to add it")


email = "jacob.a.rinaldi@gmail.com"

validLang = [
    "python",
    "javascript",
    "bash",
    "ruby",
    "lua",
]

#fixing what was broken in last code commit
#install was broken due to a stupid install function that didnt work
# added automatic shebang to code if user picks
def pythonShebang():
    print("adding a shebang line to your code")
    t.sleep(1.25)
    with open(f"{dir}/{fileName}.py", "+r") as file:
        color_content = file.read()
        file.seek(0)
        file.write("#!/usr/bin/env python3\n" + color_content)
    t.sleep(1.5)
    os.chdir(dir)
    os.system(f"mv {fileName}.py {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.py")
    os.system(f"echo your command is done! run it with {commandName}")

def python():
    os.chdir(dir)
    os.system(f"mv {fileName}.py {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.py")
    os.system(f"echo your command is done! run it with {commandName}")

def jsShebang():
    print("adding a shebang line to your code")
    t.sleep(1.25)
    with open(f"{dir}/{fileName}.js", "r+") as file:
        color_content = file.read()
        file.seek(0)
        file.write("#!/usr/bin/env node\n" + color_content)
    t.sleep(1.5)
    os.chdir(dir)
    os.system(f"mv {fileName}.js {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.js")
    os.system(f"echo your command is done! run it with {commandName}")

def js():
    os.chdir(dir)
    os.system(f"mv {fileName}.js {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.js")
    os.system(f"echo your command is done! run it with {commandName}")

def bashShebang():
    print("adding a shebang line to your code")
    t.sleep(1.25)
    with open(f"{dir}/{fileName}.sh", "r+") as file:
        color_content = file.read()
        file.seek(0)
        file.write("#!/usr/bin/env bash\n" + color_content)
    t.sleep(1.5)
    os.chdir(dir)
    os.system(f"mv {fileName}.sh {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.sh")
    os.system(f"echo your command is done! run it with {commandName}")

def bash():
    os.chdir(dir)
    os.system(f"mv {fileName}.sh {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.sh")
    os.system(f"echo your command is done! run it with {commandName}")

def rubyShebang():
    print("adding a shebang line to your code")
    t.sleep(1.25)
    with open(f"{dir}/{fileName}.rb", "r+") as file:
        color_content = file.read()
        file.seek(0)
        file.write("#!/usr/bin/env ruby\n" + color_content)
    t.sleep(1.5)
    os.chdir(dir)
    os.system(f"mv {fileName}.rb {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.rb")
    os.system(f"echo your command is done! run it with {commandName}")

def ruby():
    os.chdir(dir)
    os.system(f"mv {fileName}.rb {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.rb")
    os.system(f"echo your command is done! run it with {commandName}")

def luaShebang():
    print("adding a shebang line to your code")
    t.sleep(1.25)
    with open(f"{dir}/{fileName}.lua", "r+") as file:
        color_content = file.read()
        file.seek(0)
        file.write("#!/usr/bin/env lua\n" + color_content)
    t.sleep(1.5)
    os.chdir(dir)
    os.system(f"mv {fileName}.lua {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.lua")
    os.system(f"echo your command is done! run it with {commandName}")

def lua():
    os.chdir(dir)
    os.system(f"mv {fileName}.lua {commandName}")
    os.system(f"chmod +x {commandName}")
    os.system(f"sudo mv {commandName} /usr/local/bin")
    os.system(f"sudo cp /usr/local/bin/{commandName} .")
    os.system(f"mv {commandName} {fileName}.lua")
    os.system(f"echo your command is done! run it with {commandName}")

def main():
    if lang in validLang:
        if lang.lower() == "python":
            if shebang.lower() == "yes":
                pythonShebang()
            else:
                python()
        if lang.lower() == "javascript":
            if shebang.lower() == "yes":
                jsShebang()
            else:
                js()
        if lang.lower() == "bash":
            if shebang.lower() == "yes":
                bashShebang()
            else:
                bash()
        if lang.lower() == "ruby":
            if shebang.lower() == "yes":
                rubyShebang()
            else:
                ruby()
        if lang.lower() == "lua":
            if shebang.lower() == "yes":
                luaShebang()
            else:
                lua()
        else:
            print(f"Langauge not supported open an issue on github or email me at {email}")

main()
