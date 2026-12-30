from game.game import Game
from recognizer.recognizer import Recognizer

def main():
    camera_feed = Recognizer()
    game = Game(camera_feed)
    try:
        game.play()
    finally:
        camera_feed.close()

if __name__ == "__main__":
    main()