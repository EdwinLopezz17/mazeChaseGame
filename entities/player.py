import pygame
from core.settings import TILE_SIZE, PLAYER_SPEED, PLAYER_COLOR

class Player:
    MARGIN = 10

    def __init__(self, col:int, fil:int):
        tam = TILE_SIZE - self.MARGIN * 2
        self.rect = pygame.Rect(
            col * TILE_SIZE + self.MARGIN,
            fil * TILE_SIZE + self.MARGIN,
            tam, tam
        )
        self.speed = PLAYER_SPEED
        self.life = True

    def move(self, dx:int, dy:int, walls:list[pygame.Rect]):
        self.rect.x += dx
        for wall in walls:
            if self.rect.colliderect(wall):
                if dx > 0: self.rect.right = wall.left
                if dx < 0: self.rect.left = wall.right

        self.rect.y += dy
        for wall in walls:
            if self.rect.colliderect(wall):
                if dy > 0: self.rect.bottom = wall.top
                if dy < 0: self.rect.top = wall.bottom

    def process_input(self, keys) -> tuple[int, int]:
        dx = dy = 0
        if keys[pygame.K_a] or keys[pygame.K_LEFT]: dx = -self.speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]: dx = self.speed
        if keys[pygame.K_w] or keys[pygame.K_UP]: dy = -self.speed
        if keys[pygame.K_s] or keys[pygame.K_DOWN]: dy = self.speed
        return dx, dy

    def update(self, keys, walls: list[pygame.Rect]):
        dx, dy = self.process_input(keys)
        self.move(dx, dy, walls)

    def draw(self, screen: pygame.Surface, color=PLAYER_COLOR):
        pygame.draw.rect(screen, color, self.rect, border_radius=4)

            

