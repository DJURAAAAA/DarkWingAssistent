from ddgs import DDGS
import webbrowser

def imageSearch(image):
    with DDGS() as ddgs:
        results = ddgs.images(
            image.partition("image")[2].strip(),
            max_results=5
        )

        webbrowser.open(results[0]["image"])

