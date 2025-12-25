import pygame
import edge_tts
import os

def speak(text):
    voice="en-US-AndrewMultilingualNeural"
    data = f'py -m edge_tts --voice "{voice}" --text "{text}" --write-media "data.mp3"'

    os.system(data)
    pygame.mixer.init()
    pygame.mixer.music.load("data.mp3")
    print(f"Speaking: {text}")
    try:
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
    except Exception as e:
        print(e)
    finally:
        pygame.mixer.music.stop()
        pygame.mixer.quit()
