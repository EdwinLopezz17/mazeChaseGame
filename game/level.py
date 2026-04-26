import json
import pygame
from core.settings import TILE_SIZE

TILE_SPAWN = 2
TILE_TARGET = 3
TILE_WALL = 1
TILE_ENEMY = 4

class Level:
    def __init__(self, json_file: str):
        with open(json_file) as f:
            datas = json.load(f)

        self.name = datas['name']
        self.matrix = datas['matrix']
        self.walls: list[pygame.Rect] = []
        self.targets: list[pygame.Rect] = []
        self.spawns_player: list[tuple[int, int]] = []
        self.spawns_enemy: list[tuple[int, int]] = []

        self._parse_matrix()

    def _parse_matrix(self):
        for fil_i, fil in enumerate(self.matrix):
            for col_i, val in enumerate(fil):
                rect = pygame.Rect(col_i * TILE_SIZE, fil_i * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                
                if val == TILE_WALL:
                    self.walls.append(rect)
                elif val == TILE_SPAWN:
                    self.spawns_player.append((col_i, fil_i))
                elif val == TILE_TARGET:
                    self.targets.append(rect)
                elif val == TILE_ENEMY:
                    self.spawns_enemy.append((col_i, fil_i))

    @property
    def width(self) -> int:
        return len(self.matrix[0]) * TILE_SIZE

    @property
    def height(self) -> int:
        return len(self.matrix) * TILE_SIZE

    def draw(self, screen: pygame.Surface, wall_color, board_color, target_color):
        for wall in self.walls:
            pygame.draw.rect(screen, wall_color, wall)
            pygame.draw.rect(screen, board_color, wall, 1)
        
        for target in self.targets:
            pygame.draw.rect(screen, target_color, target, border_radius=4)

