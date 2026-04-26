import sys
import pygame
from core.settings import *
from game.level import Level
from entities.player import Player

class Engine:
    def __init__(self):
        pygame.init()
        self.current_level: Level | None = None
        self.player: Player | None = None
        self.screen: pygame.Surface | None = None
        self.clock = pygame.time.Clock()
        self.running = False

    def load_level(self, json_path: str):
        self.current_level = Level(json_path)

        self.screen = pygame.display.set_mode(
            (self.current_level.width, self.current_level.height)
        )

        pygame.display.set_caption(f"Maze - {self.current_level.name}")

        col, fil = self.current_level.spawns_player[0]
        self.player = Player(col, fil)

    def run(self):
        if self.current_level is None:
            raise Exception("No level loaded")

        self.running = True
        while self.running:
            self._events()
            self._update()
            self._draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

    def _events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

    def _update(self):
        keys = pygame.key.get_pressed()
        self.player.update(keys, self.current_level.walls)
        self._check_targets()

    def _check_targets(self):
        for target in self.current_level.targets:
            if self.player.rect.colliderect(target):
                print("Target reached!")

    def _draw(self):
        self.screen.fill(FOUNDATION_COLOR)
        self.current_level.draw(
            self.screen, WALL_COLOR, BOARD_COLOR, TARGET_COLOR
        )
        self.player.draw(self.screen)
        pygame.display.flip()

