from ddgs import DDGS

def searchNetwork(input:str):
    with DDGS() as ddgs:
        results = ddgs.text(
                input.partition("search")[2].strip(),
            max_results=3
        )

        for result in results:
            speak(result["body"][:100])
