# sprites.py - Pixel Art Version (16x16 sprites, zoom-independent)

import pygame
import math
import random

# In sprites.py, at the top:

class SpriteManager:
    def __init__(self, sprite_size=16):  # Force 16x16
        self.sprite_size = 16
        self.sprites = {}
        self.create_all_sprites()

    # All sprite creation methods should create 16x16 surfaces
    # ... rest of the sprite methods ...
    def create_all_sprites(self):
        """Create all 16x16 pixel art sprites"""

        # Animals
        self.sprites['chicken'] = self.create_chicken_sprite()
        self.sprites['cow'] = self.create_cow_sprite()
        self.sprites['pig'] = self.create_pig_sprite()
        self.sprites['sheep'] = self.create_sheep_sprite()
        self.sprites['horse'] = self.create_horse_sprite()
        self.sprites['dog'] = self.create_dog_sprite()
        self.sprites['cat'] = self.create_cat_sprite()
        self.sprites['turtle'] = self.create_turtle_sprite()
        self.sprites['lizard'] = self.create_lizard_sprite()
        self.sprites['snake'] = self.create_snake_sprite()
        self.sprites['fish'] = self.create_fish_sprite()
        self.sprites['bee'] = self.create_bee_sprite()

        # Creatures
        self.sprites['spider'] = self.create_spider_sprite()
        self.sprites['scorpion'] = self.create_scorpion_sprite()
        self.sprites['giant_scorpion'] = self.create_giant_scorpion_sprite()
        self.sprites['dragon'] = self.create_dragon_sprite()
        self.sprites['unicorn'] = self.create_unicorn_sprite()
        self.sprites['fairy'] = self.create_fairy_sprite()

        # Humans
        self.sprites['human'] = self.create_human_sprite()
        self.sprites['alien'] = self.create_alien_sprite()

        # Items
        self.sprites['rock'] = self.create_rock_sprite()
        self.sprites['stone'] = self.create_small_stone_sprite()
        self.sprites['stick'] = self.create_stick_sprite()
        self.sprites['egg'] = self.create_egg_sprite()
        self.sprites['tomato'] = self.create_tomato_sprite()
        self.sprites['mushroom'] = self.create_mushroom_sprite()
        self.sprites['gold_nugget'] = self.create_gold_nugget_sprite()

        # Tools
        self.sprites['sword'] = self.create_sword_sprite()
        self.sprites['pickaxe'] = self.create_pickaxe_sprite()
        self.sprites['axe'] = self.create_axe_sprite()
        self.sprites['shovel'] = self.create_shovel_sprite()

        # Default
        self.sprites['default'] = self.create_default_sprite()

    def _set_pixel(self, surf, x, y, color):
        """Helper to set a pixel with bounds checking"""
        if 0 <= x < 16 and 0 <= y < 16:
            surf.set_at((x, y), color)

    def _draw_line(self, surf, x1, y1, x2, y2, color):
        """Draw a pixel art line"""
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        x, y = x1, y1
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy

        while True:
            self._set_pixel(surf, x, y, color)
            if x == x2 and y == y2:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    # ========== ANIMAL SPRITES (16x16) ==========

    def create_chicken_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (yellow)
        for x in range(5, 12):
            for y in range(8, 13):
                self._set_pixel(surf, x, y, (255, 220, 100))
        # Head
        for x in range(10, 14):
            for y in range(5, 9):
                self._set_pixel(surf, x, y, (255, 220, 100))
        # Comb (red)
        self._set_pixel(surf, 11, 4, (255, 0, 0))
        self._set_pixel(surf, 12, 4, (255, 0, 0))
        # Beak (orange)
        self._set_pixel(surf, 13, 6, (255, 100, 0))
        # Eye (black)
        self._set_pixel(surf, 12, 6, (0, 0, 0))
        # Wing
        for x in range(6, 9):
            for y in range(9, 12):
                self._set_pixel(surf, x, y, (230, 190, 80))
        return surf

    def create_cow_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (white)
        for x in range(3, 14):
            for y in range(8, 14):
                self._set_pixel(surf, x, y, (255, 255, 255))
        # Spots (black)
        for x in range(5, 8):
            for y in range(9, 12):
                self._set_pixel(surf, x, y, (0, 0, 0))
        self._set_pixel(surf, 10, 10, (0, 0, 0))
        self._set_pixel(surf, 11, 11, (0, 0, 0))
        # Head
        for x in range(12, 16):
            for y in range(5, 9):
                self._set_pixel(surf, x, y, (255, 255, 255))
        # Nose
        self._set_pixel(surf, 14, 7, (255, 200, 200))
        # Eye
        self._set_pixel(surf, 13, 6, (0, 0, 0))
        # Horns
        self._set_pixel(surf, 13, 4, (200, 180, 140))
        self._set_pixel(surf, 14, 4, (200, 180, 140))
        return surf

    def create_pig_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (pink)
        for x in range(4, 13):
            for y in range(8, 14):
                self._set_pixel(surf, x, y, (255, 180, 180))
        # Head
        for x in range(11, 16):
            for y in range(5, 9):
                self._set_pixel(surf, x, y, (255, 180, 180))
        # Snout
        for x in range(13, 16):
            for y in range(6, 8):
                self._set_pixel(surf, x, y, (220, 140, 140))
        # Eyes
        self._set_pixel(surf, 12, 6, (0, 0, 0))
        # Ears
        self._set_pixel(surf, 11, 4, (255, 180, 180))
        self._set_pixel(surf, 13, 4, (255, 180, 180))
        return surf

    def create_sheep_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Fluffy body (white)
        for x in range(3, 14):
            for y in range(7, 14):
                self._set_pixel(surf, x, y, (240, 240, 240))
        # Extra fluff
        for x in range(4, 13):
            for y in range(6, 8):
                self._set_pixel(surf, x, y, (250, 250, 250))
        # Head (dark)
        for x in range(12, 16):
            for y in range(4, 8):
                self._set_pixel(surf, x, y, (60, 60, 60))
        # Eye
        self._set_pixel(surf, 13, 5, (0, 0, 0))
        # Legs
        self._set_pixel(surf, 5, 13, (80, 80, 80))
        self._set_pixel(surf, 6, 13, (80, 80, 80))
        self._set_pixel(surf, 10, 13, (80, 80, 80))
        self._set_pixel(surf, 11, 13, (80, 80, 80))
        return surf

    def create_horse_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (brown)
        for x in range(3, 13):
            for y in range(8, 14):
                self._set_pixel(surf, x, y, (139, 69, 19))
        # Neck
        for x in range(10, 14):
            for y in range(4, 9):
                self._set_pixel(surf, x, y, (139, 69, 19))
        # Head
        for x in range(12, 16):
            for y in range(2, 6):
                self._set_pixel(surf, x, y, (139, 69, 19))
        # Mane
        for x in range(11, 14):
            for y in range(3, 7):
                self._set_pixel(surf, x, y, (80, 40, 20))
        # Eye
        self._set_pixel(surf, 14, 3, (0, 0, 0))
        return surf

    def create_dog_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (brown)
        for x in range(4, 13):
            for y in range(8, 14):
                self._set_pixel(surf, x, y, (139, 90, 43))
        # Head
        for x in range(11, 16):
            for y in range(5, 9):
                self._set_pixel(surf, x, y, (139, 90, 43))
        # Ears
        self._set_pixel(surf, 11, 4, (100, 60, 30))
        self._set_pixel(surf, 13, 4, (100, 60, 30))
        # Eye
        self._set_pixel(surf, 13, 6, (0, 0, 0))
        # Nose
        self._set_pixel(surf, 15, 7, (0, 0, 0))
        # Tail
        for x in range(3, 6):
            self._set_pixel(surf, x, 7, (139, 90, 43))
        return surf

    def create_cat_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (orange)
        for x in range(5, 13):
            for y in range(8, 14):
                self._set_pixel(surf, x, y, (255, 140, 40))
        # Head
        for x in range(11, 16):
            for y in range(5, 9):
                self._set_pixel(surf, x, y, (255, 140, 40))
        # Pointy ears
        self._set_pixel(surf, 11, 4, (255, 140, 40))
        self._set_pixel(surf, 13, 4, (255, 140, 40))
        # Eyes
        self._set_pixel(surf, 12, 6, (0, 200, 0))
        self._set_pixel(surf, 14, 6, (0, 200, 0))
        # Tail
        for x in range(3, 6):
            self._set_pixel(surf, x, 9, (255, 140, 40))
        return surf

    def create_turtle_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Shell (green)
        for x in range(3, 14):
            for y in range(7, 14):
                self._set_pixel(surf, x, y, (60, 100, 50))
        # Shell pattern
        self._draw_line(surf, 6, 7, 6, 13, (40, 70, 30))
        self._draw_line(surf, 10, 7, 10, 13, (40, 70, 30))
        self._draw_line(surf, 3, 10, 13, 10, (40, 70, 30))
        # Head
        for x in range(12, 16):
            for y in range(4, 8):
                self._set_pixel(surf, x, y, (80, 130, 70))
        # Eye
        self._set_pixel(surf, 14, 5, (0, 0, 0))
        # Legs
        self._set_pixel(surf, 4, 13, (80, 130, 70))
        self._set_pixel(surf, 11, 13, (80, 130, 70))
        return surf

    def create_lizard_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (green)
        for x in range(5, 12):
            for y in range(8, 12):
                self._set_pixel(surf, x, y, (70, 130, 60))
        # Head
        for x in range(11, 15):
            for y in range(6, 10):
                self._set_pixel(surf, x, y, (70, 130, 60))
        # Eye
        self._set_pixel(surf, 13, 7, (0, 0, 0))
        # Tail
        for x in range(2, 6):
            self._set_pixel(surf, x, 9, (70, 130, 60))
        # Legs
        self._set_pixel(surf, 6, 12, (70, 130, 60))
        self._set_pixel(surf, 9, 12, (70, 130, 60))
        return surf

    def create_snake_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body segments
        segments = [(3, 10), (5, 9), (7, 8), (9, 8), (11, 9), (13, 10)]
        for i, (x, y) in enumerate(segments):
            for dx in range(-1, 2):
                for dy in range(-1, 2):
                    self._set_pixel(surf, x + dx, y + dy, (70, 130, 60))
        # Head
        for x in range(13, 16):
            for y in range(9, 12):
                self._set_pixel(surf, x, y, (70, 130, 60))
        # Eye
        self._set_pixel(surf, 14, 9, (0, 0, 0))
        return surf

    def create_fish_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body
        for x in range(4, 13):
            for y in range(7, 11):
                self._set_pixel(surf, x, y, (100, 150, 200))
        # Tail
        for x in range(2, 5):
            for y in range(8, 10):
                self._set_pixel(surf, x, y, (80, 130, 180))
        # Fin
        for x in range(7, 10):
            for y in range(5, 7):
                self._set_pixel(surf, x, y, (80, 130, 180))
        # Eye
        self._set_pixel(surf, 10, 8, (0, 0, 0))
        return surf

    def create_bee_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body
        for x in range(6, 12):
            for y in range(7, 11):
                self._set_pixel(surf, x, y, (255, 200, 40))
        # Stripes
        for y in range(7, 11):
            self._set_pixel(surf, 8, y, (40, 40, 40))
            self._set_pixel(surf, 10, y, (40, 40, 40))
        # Wings
        self._set_pixel(surf, 7, 5, (200, 220, 255, 180))
        self._set_pixel(surf, 10, 5, (200, 220, 255, 180))
        # Eye
        self._set_pixel(surf, 11, 8, (0, 0, 0))
        return surf

    # ========== CREATURE SPRITES ==========

    def create_spider_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body
        for x in range(5, 12):
            for y in range(7, 12):
                self._set_pixel(surf, x, y, (60, 40, 40))
        # Legs
        leg_positions = [(4, 7), (3, 9), (4, 11), (12, 7), (13, 9), (12, 11)]
        for x, y in leg_positions:
            self._set_pixel(surf, x, y, (60, 40, 40))
        # Eyes
        self._set_pixel(surf, 6, 6, (255, 0, 0))
        self._set_pixel(surf, 8, 6, (255, 0, 0))
        return surf

    def create_scorpion_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body
        for x in range(6, 12):
            for y in range(8, 12):
                self._set_pixel(surf, x, y, (100, 60, 40))
        # Tail
        for x in range(3, 7):
            self._set_pixel(surf, x, 7, (100, 60, 40))
        # Stinger
        self._set_pixel(surf, 2, 6, (150, 80, 60))
        # Claws
        self._set_pixel(surf, 12, 7, (100, 60, 40))
        self._set_pixel(surf, 12, 11, (100, 60, 40))
        return surf

    def create_giant_scorpion_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Larger body
        for x in range(4, 13):
            for y in range(7, 13):
                self._set_pixel(surf, x, y, (120, 70, 50))
        # Tail
        for x in range(2, 5):
            self._set_pixel(surf, x, 6, (120, 70, 50))
        self._set_pixel(surf, 1, 5, (180, 100, 80))
        # Large claws
        self._set_pixel(surf, 13, 6, (120, 70, 50))
        self._set_pixel(surf, 13, 12, (120, 70, 50))
        # Red eyes
        self._set_pixel(surf, 5, 6, (255, 0, 0))
        self._set_pixel(surf, 8, 6, (255, 0, 0))
        return surf

    def create_dragon_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (dark red)
        for x in range(4, 13):
            for y in range(7, 13):
                self._set_pixel(surf, x, y, (100, 60, 50))
        # Wings
        for x in range(2, 5):
            for y in range(4, 7):
                self._set_pixel(surf, x, y, (150, 100, 80))
        for x in range(12, 15):
            for y in range(4, 7):
                self._set_pixel(surf, x, y, (150, 100, 80))
        # Head
        for x in range(11, 16):
            for y in range(5, 9):
                self._set_pixel(surf, x, y, (100, 60, 50))
        # Fire
        self._set_pixel(surf, 15, 6, (255, 100, 0))
        self._set_pixel(surf, 15, 7, (255, 100, 0))
        # Eye
        self._set_pixel(surf, 13, 6, (255, 100, 0))
        return surf

    def create_unicorn_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (white)
        for x in range(4, 13):
            for y in range(7, 13):
                self._set_pixel(surf, x, y, (255, 255, 255))
        # Head
        for x in range(11, 16):
            for y in range(4, 8):
                self._set_pixel(surf, x, y, (255, 255, 255))
        # Horn (gold)
        self._set_pixel(surf, 14, 3, (255, 215, 0))
        self._set_pixel(surf, 13, 2, (255, 215, 0))
        # Mane (rainbow)
        colors = [(255, 100, 100), (255, 200, 100), (255, 255, 100), (100, 255, 100)]
        for i, color in enumerate(colors):
            self._set_pixel(surf, 12 + i, 4, color)
        # Eye
        self._set_pixel(surf, 13, 6, (150, 50, 200))
        return surf

    def create_fairy_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Glow
        for x in range(5, 12):
            for y in range(5, 12):
                self._set_pixel(surf, x, y, (255, 255, 200, 100))
        # Body (small)
        self._set_pixel(surf, 8, 8, (200, 150, 255))
        # Wings
        self._set_pixel(surf, 6, 6, (200, 220, 255, 150))
        self._set_pixel(surf, 10, 6, (200, 220, 255, 150))
        # Sparkles
        self._set_pixel(surf, 4, 5, (255, 255, 100))
        self._set_pixel(surf, 12, 5, (255, 255, 100))
        self._set_pixel(surf, 8, 4, (255, 255, 100))
        return surf

    # ========== HUMAN SPRITES ==========

    def create_human_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (blue shirt)
        for x in range(5, 11):
            for y in range(8, 14):
                self._set_pixel(surf, x, y, (100, 150, 255))
        # Head
        for x in range(6, 10):
            for y in range(4, 8):
                self._set_pixel(surf, x, y, (255, 220, 180))
        # Hair
        for x in range(6, 10):
            self._set_pixel(surf, x, 3, (80, 60, 40))
        # Eyes
        self._set_pixel(surf, 7, 5, (0, 0, 0))
        self._set_pixel(surf, 9, 5, (0, 0, 0))
        # Legs (pants)
        self._set_pixel(surf, 6, 13, (50, 50, 150))
        self._set_pixel(surf, 9, 13, (50, 50, 150))
        return surf

    def create_alien_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Body (green)
        for x in range(5, 12):
            for y in range(7, 13):
                self._set_pixel(surf, x, y, (100, 200, 100))
        # Large head
        for x in range(6, 11):
            for y in range(3, 8):
                self._set_pixel(surf, x, y, (100, 200, 100))
        # Big eyes
        self._set_pixel(surf, 7, 4, (0, 0, 0))
        self._set_pixel(surf, 9, 4, (0, 0, 0))
        self._set_pixel(surf, 6, 3, (255, 255, 255))
        self._set_pixel(surf, 8, 3, (255, 255, 255))
        return surf

    # ========== ITEM SPRITES ==========

    def create_rock_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Rock shape
        for x in range(4, 13):
            for y in range(5, 12):
                if (x - 6) ** 2 + (y - 7) ** 2 < 25:
                    self._set_pixel(surf, x, y, (120, 120, 125))
        # Highlight
        self._set_pixel(surf, 5, 6, (150, 150, 155))
        return surf

    def create_small_stone_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Small stone
        for x in range(6, 11):
            for y in range(6, 11):
                if (x - 8) ** 2 + (y - 8) ** 2 < 9:
                    self._set_pixel(surf, x, y, (140, 140, 145))
        return surf

    def create_stick_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Stick
        self._draw_line(surf, 3, 12, 13, 4, (139, 90, 43))
        self._draw_line(surf, 4, 12, 12, 5, (160, 110, 70))
        return surf

    def create_egg_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Egg shape
        for x in range(5, 12):
            for y in range(4, 12):
                if (x - 8) ** 2 / 9 + (y - 8) ** 2 / 16 < 1:
                    self._set_pixel(surf, x, y, (255, 255, 240))
        return surf

    def create_tomato_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Tomato (red circle)
        for x in range(4, 13):
            for y in range(4, 13):
                if (x - 8) ** 2 + (y - 8) ** 2 < 25:
                    self._set_pixel(surf, x, y, (220, 40, 40))
        # Stem
        self._set_pixel(surf, 8, 3, (40, 100, 40))
        return surf

    def create_mushroom_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Stem
        for x in range(7, 10):
            for y in range(9, 13):
                self._set_pixel(surf, x, y, (240, 240, 220))
        # Cap
        for x in range(4, 13):
            for y in range(5, 10):
                if (x - 8) ** 2 / 9 + (y - 7) ** 2 / 4 < 1:
                    self._set_pixel(surf, x, y, (200, 60, 60))
        # Spots
        self._set_pixel(surf, 6, 6, (255, 255, 255))
        self._set_pixel(surf, 9, 7, (255, 255, 255))
        self._set_pixel(surf, 7, 8, (255, 255, 255))
        return surf

    def create_gold_nugget_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Nugget
        for x in range(5, 12):
            for y in range(5, 12):
                if random.random() < 0.6:
                    self._set_pixel(surf, x, y, (255, 215, 0))
        # Shine
        self._set_pixel(surf, 6, 6, (255, 240, 100))
        return surf

    # ========== TOOL SPRITES ==========

    def create_sword_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Blade
        self._draw_line(surf, 8, 2, 8, 11, (200, 200, 210))
        self._draw_line(surf, 7, 2, 7, 11, (200, 200, 210))
        # Guard
        self._draw_line(surf, 4, 9, 12, 9, (200, 200, 210))
        # Handle
        self._draw_line(surf, 8, 12, 8, 14, (139, 90, 43))
        return surf

    def create_pickaxe_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Handle
        self._draw_line(surf, 4, 11, 12, 5, (139, 90, 43))
        # Head
        self._set_pixel(surf, 12, 3, (120, 120, 125))
        self._set_pixel(surf, 13, 4, (120, 120, 125))
        self._set_pixel(surf, 11, 4, (120, 120, 125))
        return surf

    def create_axe_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Handle
        self._draw_line(surf, 4, 11, 11, 5, (139, 90, 43))
        # Head
        for x in range(11, 14):
            for y in range(2, 5):
                self._set_pixel(surf, x, y, (120, 120, 125))
        return surf

    def create_shovel_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Handle
        self._draw_line(surf, 8, 3, 8, 10, (139, 90, 43))
        # Blade
        for x in range(5, 12):
            for y in range(10, 14):
                self._set_pixel(surf, x, y, (120, 120, 125))
        return surf

    def create_default_sprite(self):
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        # Question mark
        for x in range(4, 13):
            for y in range(4, 13):
                self._set_pixel(surf, x, y, (150, 150, 150))
        return surf

    def get_sprite(self, name):
        """Get a sprite by name"""
        return self.sprites.get(name, self.sprites.get('default', self.sprites['default']))