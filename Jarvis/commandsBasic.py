import psutil
import os
import time as t
import pyperclip
import pyautogui
import subprocess
commonActions = ["open","close","calculate"]

def detectAction(userInput):
    found_action = ""
    for text in userInput.split(" "):
        for action in commonActions:
            if text == action:
                found_action = text

    return found_action


def openApp(input:str , listOfPrograms , target_program):
    if detectAction(input) == "open":
        full_exe_path = listOfPrograms[target_program]
        # print(f"Found path for {target_program}: {full_exe_path}")
        t.sleep(2)
        subprocess.Popen(full_exe_path)
        return "Opening {}...".format(target_program)


def closeApp(input:str , listOfPrograms , target_program):
    if detectAction(input) == "close":
        full_exe_path = listOfPrograms[target_program]
        # print(f"Found path for {target_program}: {full_exe_path}")
        target_exe_name = os.path.basename(full_exe_path).lower()
        is_running = False
        t.sleep(2)
        for process in psutil.process_iter(['name']):
            try:
                # Check if this process matches our target executable name
                if process.info['name'] and process.info['name'].lower() == target_exe_name:
                    is_running = True
                    # print(f"Found running instance of {target_program} (PID: {process.pid}). Closing it now...")

                    # Terminate the program cleanly
                    process.terminate()

            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                # Skip system processes that Python isn't allowed to touch
                continue

        if not is_running:
            print(f"'{target_program}' ({target_exe_name}) is not currently open/running.")
    return "Closing {}..".format(target_program)




def calculate(problem):
    if detectAction(problem) == (""
                                 "calculate"):
        problem.partition("calculate")[2].strip()
        subprocess.Popen("calc.exe")



        t.sleep(3)
        pyautogui.write(problem, interval=0.1)

        pyautogui.press("enter")

        t.sleep(2)

        pyautogui.hotkey("ctrl", "c")

        total_answer = pyperclip.paste()
        t.sleep(5)
        subprocess.run(["taskkill", "/f", "/im", "CalculatorApp.exe"])
        return "Calculating, give me a few seconds... | " + total_answer

def typeAplication(desktopPrograms , user_sentence):
    for key , value in desktopPrograms.items():
        for word in user_sentence.split(" "):
            if word == key:
                return True
    return False



