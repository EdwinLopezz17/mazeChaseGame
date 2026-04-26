from game.engine import Engine

if __name__ == "__main__":
    engine = Engine()
    engine.load_level("data/levels/level_01.json")
    engine.run()