package main

import (
	"fmt"
	"log"
	"os"
	"os/exec"
	"path/filepath"
	"strings"

	"github.com/gen2brain/beeep"
	//notifactions aka. useless
)

func main() {
	// 9 errors without... still a warning tho... my code CANNOT be that bad
	if len(os.Args) < 3 {
		fmt.Println("Usage: mkcmd <full path (ex. Downloads/Main.py)> <command name>")
		os.Exit(1)
	}
	path := os.Args[1]
	cmdName := os.Args[1]
	extension := filepath.Ext(path)
	prjName := strings.TrimSuffix(filepath.Base(path), extension)
	script := prjName + extension

	//the magic behind it all
	os.Chdir(path)
	err := os.Rename(script, cmdName)
	if err != nil {
		log.Fatal(err)
	}
	err = os.Chmod(cmdName, 0755)
	if err != nil {
		log.Fatal(err)
	}
	//have to stay with exec.Command and not os.Rename due to sudo
	smv := exec.Command("sudo", "mv", cmdName, "/usr/local/bin")
	err = smv.Run()
	if err != nil {
		log.Fatal(err)
	}
	//same case with this uses sudo
	scp := exec.Command("sudo", "cp", "/usr/local/bin"+cmdName)
	err = scp.Run()
	if err != nil {
		log.Fatal(err)
	}
	err = os.Rename(cmdName, script)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("your command is finshed run it anywhere with", cmdName)
	beeep.Notify("Mkcmd", "Your command is finshed!", "")
}
