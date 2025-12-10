from os import get_terminal_size, system, environ, name
environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
from time import time, sleep
from sys import stdout
from PIL import Image
import pygame.mixer
ASCII = [' ', '.', ':', '-', '=', '+', '*', '#', '%', '@']
FPS = 1/30

pygame.mixer.init()
pygame.mixer.music.load("audio.wav")
stdout.write("\033[?1049h\033[?25l")
stdout.flush()
try:
    for i in range(6572):
        start = time()
        columns, lines = get_terminal_size()
        lines += 1
        im = Image.open(f"img/{i + 1}.png").convert("L")
        iwidth, iheight = im.size
        font_ratio = 0.55
        ratio = min(columns / iwidth, lines / (iheight * font_ratio))
        width, height = int(iwidth * ratio), int(iheight * ratio * font_ratio)
        im = im.resize((width, height))
        im = im.load()
        a = []
        ws = " " * int((columns - width) / 2) if columns > lines else ""
        hs = "\n" * int((lines - height) / 2) if (lines - height) > 0 else ""
        for y in range(height):
            s = ""
            s += ws
            for x in range(width):
                s += ASCII[int(((im[x, y]) / 255) * (len(ASCII) - 1))]
            s += ws
            a.append(s)

        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.play()
        system("cls" if name == "nt" else "clear")
        print("\033[H" + hs + "\n".join(a) + hs, end="", flush=True)

        elapsed = time() - start
        if elapsed < FPS:
            sleep(FPS - elapsed)
except KeyboardInterrupt:
    pass
finally:
    stdout.write("\033[?1049l\033[?25h")
    stdout.flush()