from .text_search import searchNetwork
from .image_search import imageSearch
from .music_search import musicSearch
from .video_search import videoSearch
from listen_speak import speak
listSearch = ["search" , "audio" , "video" , "image"]

def typeSearch(searchGuestion):
    found_search = ""
    for search in searchGuestion.split(" "):
        for itemSearch in listSearch:
            if search == itemSearch:
                found_search = itemSearch
    return found_search

def mainSEARCH(user_input):
    if typeSearch(user_input) == "search":
        searchNetwork(user_input)
        return "SEARCH_DONE | Searching on network ... "
    elif typeSearch(user_input) == "audio":
        musicSearch(user_input)
        return "SEARCH_DONE | Searching audio ... "
    elif typeSearch(user_input) == "image":
        imageSearch(user_input)
        return "SEARCH_DONE | Searching image ... "
    elif typeSearch(user_input) == "video":
        videoSearch(user_input)
        return "SEARCH_DONE | Searching video ... "
    else:
        return "Can you repeat your guestion please | EMPTY"