from ddgs import DDGS
import webbrowser

def videoSearch(video):
    with DDGS() as ddgs:
        results = ddgs.videos(
            video.partition("video")[2].strip(),
            max_results=5
        )
    webbrowser.open(results[0]["content"])

