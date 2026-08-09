from listen_speak import speak
from unlock import unlockBot
from programs import get_executable_paths
from commandsBasic import openApp , closeApp , calculate , typeAplication
from splitUserReguest import resolveProgram
from search.main_search import mainSEARCH
import socket
import json
import threading
"""
assistentMode = unlockBot(listen , True , speak)
text = "can u find me audio Korak do nervnog sloma"
while assistentMode:
    print(f"User : {text}")
    cleaned_text = resolveProgram(get_executable_paths(),text)
    if cleaned_text:
        openApp(text, get_executable_paths(), cleaned_text[0])
        closeApp(text, get_executable_paths(), cleaned_text[0])
    elif mainSEARCH(text) == "SEARCH_DONE":
        mainSEARCH(text)
    else:
        speak("U ARE STUPID")
"""
def choiceTypeOUTPUT(typeInput , message):
    if typeInput == "VC":
        threading.Thread(
            target=speak,
            args=(message,)
        ).start()
        return "VOICE_DONE"
    elif typeInput == "TXT":
        return message , "DONE"
    else:
        return None
def assistent_server():
    # 1. Define network location (localhost on an unprivileged port)
    HOST = '127.0.0.1'
    PORT = 9000
    # 2. Initialize an IPv4 (AF_INET) and TCP (SOCK_STREAM) socket
    # The 'with' statement safely cleans up and closes resources when done
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:

        # Prevent "Address already in use" errors on restarts
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # 3. Bind the socket to the network interface and port
        server_socket.bind((HOST, PORT))

        # 4. Turn on listening mode
        server_socket.listen()
        print(f"[*] Server is listening on {HOST}:{PORT}...")
        while True:
            client_socket, client_address = server_socket.accept()

            with client_socket:

                print("Connected:", client_address)

                data = client_socket.recv(1024)

                if data:
                    dataMessage = json.loads(data.decode("utf-8"))

                    say_message = ""

                    searchMessage = mainSEARCH(dataMessage["Message"].lower())
                    cleaned_text = resolveProgram(
                        get_executable_paths(),
                        dataMessage["Message"].lower()
                    )

                    if cleaned_text:
                        if "open" in dataMessage["Message"].lower():
                            say_message = openApp(
                                dataMessage["Message"].lower(),
                                get_executable_paths(),
                                cleaned_text[0]
                            )
                        else:
                            say_message = closeApp(
                                dataMessage["Message"].lower(),
                                get_executable_paths(),
                                cleaned_text[0]
                            )

                    elif searchMessage:
                        searchReg, _, textOut = searchMessage.partition("|")
                        textOut = textOut.strip()

                        if textOut != "EMPTY":
                            say_message = textOut

                    print("TYPE:", dataMessage["Type"])
                    print("MESSAGE:", say_message)
                    if dataMessage["Message"].lower() in ["hi" , "hello"]:
                        say_message = "Hi how are you? How i can help you today 😆"
                    if dataMessage["Type"] == "VC":
                        speak(say_message)
                        finalMessage = "VOICE_DONE"

                    else:
                        finalMessage = say_message

                    client_socket.sendall(
                        finalMessage.encode("utf-8")
                    )


assistent_server()









