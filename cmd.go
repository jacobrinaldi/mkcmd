package main

import (
	"fmt"
	"os"
	"os/exec"
	"time"
)

func main() {
	//var
	var lang string
	var cmdName string
	var path string
	var prjName string

	//def var
	fmt.Print("What langague was your project coded in? ")
	fmt.Scan(&lang)

	fmt.Print("What do you want to name your command")
	fmt.Scan(&cmdName)

	fmt.Print("whats the path to your project")
	fmt.Scan(&path)

	fmt.Print("whats the name of your project (WITH OUT FILE EXTENSTION)")
	fmt.Scan(&prjName)

	switch lang {
	case "python":
		//yo pass the ball
		python(path, prjName, cmdName)
	case "go", "golang":
		//yo pass the ball (go ver)
		golang(path, prjName, cmdName)
	case "lua":
		//yo pass the ball (lua ver)
		lua(path, prjName, cmdName)
	case "javascript", "js":
		//yo pass the ball (js ver)
		js(path, prjName, cmdName)
	case "bash":
		//yo pass the bash (hehe get it?)
		bash(path, prjName, cmdName)
	case "ruby":
		//yo pass the ball (ruby ver)
		ruby(path, prjName, cmdName)
	}
	default:
		fmt.Print("Langague isnt supported...")
}

func python(path, prjName, cmdName string) {
	fmt.Println("make sure you have a shebang line!")
	time.Sleep(1 * time.Second)

	os.Chdir(path)
	//lets make the command :D
	//mv
	mv1 := exec.Command("mv", prjName+".py", cmdName)
	mv1.Run()
	//chmod
	chmod := exec.Command("chmod", "+x", cmdName)
	chmod.Run()
	//sudo mv
	smv := exec.Command("sudo", "mv", cmdName, "/usr/local/bin")
	smv.Run()
	//cp
	scp := exec.Command("sudo", "cp", "/usr/local/bin"+cmdName)
	scp.Run()
	//mv
	mv2 := exec.Command("mv", cmdName, prjName+".py")
	mv2.Run()
	//FINSHED (YIPPIE :D)
	fmt.Println("YOUR COMMAND IS DONE!!! Run it anywhere with", cmdName)
}

func golang(path, prjName, cmdName string) {
	fmt.Println("so like i would put the shebang thingy here but go doenst use one sooooo")
	time.Sleep(1 * time.Second)

	os.Chdir(path)

	// lets make the command :D

	// build
	build := exec.Command("go", "build", "-o", cmdName, prjName+".go")
	build.Run()

	// chmod
	chmod := exec.Command("chmod", "+x", cmdName)
	chmod.Run()

	// sudo mv
	smv := exec.Command("sudo", "mv", cmdName, "/usr/local/bin/"+cmdName)
	smv.Run()

	// FINISHED (YIPPIE :D)
	fmt.Println("YOUR COMMAND IS DONE!!! Run it anywhere with", cmdName)
}

func lua(path, prjName, cmdName string) {
	fmt.Println("make sure you have a shebang line!")
	time.Sleep(1 * time.Second)

	os.Chdir(path)
	//lets make the command :D
	//mv
	mv1 := exec.Command("mv", prjName+".lua", cmdName)
	mv1.Run()
	//chmod
	chmod := exec.Command("chmod", "+x", cmdName)
	chmod.Run()
	//sudo mv
	smv := exec.Command("sudo", "mv", cmdName, "/usr/local/bin")
	smv.Run()
	//cp
	scp := exec.Command("sudo", "cp", "/usr/local/bin"+cmdName)
	scp.Run()
	//mv
	mv2 := exec.Command("mv", cmdName, prjName+".lua")
	mv2.Run()
	//FINSHED (YIPPIE :D)
	fmt.Println("YOUR COMMAND IS DONE!!! Run it anywhere with", cmdName)
}

func js(path, prjName, cmdName string) {
	fmt.Println("make sure you have a shebang line!")
	time.Sleep(1 * time.Second)

	os.Chdir(path)
	//lets make the command :D
	//mv
	mv1 := exec.Command("mv", prjName+".js", cmdName)
	mv1.Run()
	//chmod
	chmod := exec.Command("chmod", "+x", cmdName)
	chmod.Run()
	//sudo mv
	smv := exec.Command("sudo", "mv", cmdName, "/usr/local/bin")
	smv.Run()
	//cp
	scp := exec.Command("sudo", "cp", "/usr/local/bin"+cmdName)
	scp.Run()
	//mv
	mv2 := exec.Command("mv", cmdName, prjName+".js")
	mv2.Run()
	//FINSHED (YIPPIE :D)
	fmt.Println("YOUR COMMAND IS DONE!!! Run it anywhere with", cmdName)
}

func bash(path, prjName, cmdName string) {
	fmt.Println("make sure you have a shebang line!")
	time.Sleep(1 * time.Second)

	os.Chdir(path)
	//lets make the command :D
	//mv
	mv1 := exec.Command("mv", prjName+".sh", cmdName)
	mv1.Run()
	//chmod
	chmod := exec.Command("chmod", "+x", cmdName)
	chmod.Run()
	//sudo mv
	smv := exec.Command("sudo", "mv", cmdName, "/usr/local/bin")
	smv.Run()
	//cp
	scp := exec.Command("sudo", "cp", "/usr/local/bin"+cmdName)
	scp.Run()
	//mv
	mv2 := exec.Command("mv", cmdName, prjName+".sh")
	mv2.Run()
	//FINSHED (YIPPIE :D)
	fmt.Println("YOUR COMMAND IS DONE!!! Run it anywhere with", cmdName)
}

func ruby(path, prjName, cmdName string) {
	fmt.Println("make sure you have a shebang line!")
	time.Sleep(1 * time.Second)

	os.Chdir(path)
	//lets make the command :D
	//mv
	mv1 := exec.Command("mv", prjName+".rb", cmdName)
	mv1.Run()
	//chmod
	chmod := exec.Command("chmod", "+x", cmdName)
	chmod.Run()
	//sudo mv
	smv := exec.Command("sudo", "mv", cmdName, "/usr/local/bin")
	smv.Run()
	//cp
	scp := exec.Command("sudo", "cp", "/usr/local/bin"+cmdName)
	scp.Run()
	//mv
	mv2 := exec.Command("mv", cmdName, prjName+".rb")
	mv2.Run()
	//FINSHED (YIPPIE :D)
	fmt.Println("YOUR COMMAND IS DONE!!! Run it anywhere with", cmdName)
}
