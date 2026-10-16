import time

lyrics = [
    "I just don't wanna drop out of my high school",
    "I don't mean to do it just to look cool",
    "I don't wanna waste time...",
    "I'd rather get lost....",
    "",
    "",
    "",
    "",
    "",
    "Shawty wanna drop out of my temple",
    "I don't mean to stop her,she's way to evil ",
    "Stop at the red light....",
    "",
    "",
    "All i want is rest time....",
    "",
    "",
    
    
]

def typing_animation(text, delay=0.05):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def show_lyrics(lyrics):
    print("")
    for line in lyrics:
        typing_animation(line)
        time.sleep(0.4)
    print("")

if __name__ == "__main__":
    show_lyrics(lyrics)