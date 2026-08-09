BOT_NAME = "gemini"
#otkljucavanje robota
def unlockBot(listen , continue_trying , speak):
    assistent_mode = False  # bot je zvanicno pokrenut
    while continue_trying:
        text = listen().lower()
        print(f"User : {text}")
        if not BOT_NAME in text:
            speak("Welcome Djura , How i can help you today")
            continue_trying = False
            assistent_mode = True
        else:
            speak("Sorry u are not my owner so I cannot help you")
    return assistent_mode
