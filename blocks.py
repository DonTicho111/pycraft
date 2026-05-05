# world/blocks.py - COMPLETE WITH ALL TEXTURES
"""
Module responsible for creating and managing all block textures/surfaces.
All block surfaces are generated once at startup and stored in dictionaries.
"""

import pygame
import random
import math
from typing import Dict, List

from config import (
    VISUAL_SIZE_BASE,
    GRASS_GREEN, DARK_GRASS,
    WOOD_BROWN,
    BRICK_RED,
    LEAF_GREEN,
    SAND_YELLOW,
    CYAN,
    WATER_INDIGO,
)

# ========== BLOCK IDS ==========
# Basic blocks
DIRT = 1
GRASS = 2
STONE = 3
WOOD_LOG = 4
BRICK = 5
LEAVES = 6
SAND = 7
CYAN_BLOCK = 8
WATER = 9
GLASS = 10
WOOD_PLANKS = 11
BEDROCK = 12
DARK_STONE = 13
COBBLESTONE = 14

# Ores
IRON_ORE = 15
COAL_ORE = 16
DIAMOND_ORE = 17
GOLD_ORE = 19
COPPER_ORE = 21
LAPIS_ORE = 22
SALT = 23
GUNPOWDER_ORE = 31

# Biomes
SNOW = 24
SNOW_GRASS = 25
SANDSTONE = 56

# Special blocks
OBSIDIAN = 26
LAVA = 27
QUICKSAND = 28
STONE_BRICK = 29
LADDER = 30
FIREPLACE = 32
CHEST = 33
CRAFTING_TABLE = 34
FURNACE = 35
TORCH = 20

# Mineral blocks
GOLD_BLOCK = 36
IRON_BLOCK = 37
DIAMOND_BLOCK = 38

# Plants/Food
MELON = 39
PUMPKIN = 40
WATERMELON = 41
PINEAPPLE = 42
COCONUT = 43
BUSH = 44
CACTUS = 45
GRAVEL = 46
SUNFLOWER = 53
MARINE_SHELL = 54
SMALL_STONE = 55

# Functional
SPONGE = 47
DARK_SPONGE = 48

# Mushrooms
MUSHROOM_RED = 49
MUSHROOM_GRAY = 50
MUSHROOM_BROWN = 51
MUSHROOM_BLUE = 52

# ========== GLOBAL DICTIONARIES ==========
block_surfaces: Dict[int, pygame.Surface] = {}
shadowed_block_surfaces: Dict[int, pygame.Surface] = {}
underground_shadowed_surfaces: Dict[int, pygame.Surface] = {}

# Lava animation
lava_frames: List[pygame.Surface] = []
LAVA_ANIMATION_SPEED = 0.1
current_lava_frame = 0
lava_animation_timer = 0


def add_noise(surface: pygame.Surface, base_color: tuple, intensity: int = 15) -> None:
    """Apply subtle per-pixel color noise to make textures look more natural."""
    w, h = surface.get_size()
    pixels = pygame.surfarray.pixels3d(surface)
    for x in range(w):
        for y in range(h):
            if pixels[x, y, 3] > 0:  # Check alpha
                noise = random.randint(-intensity, intensity)
                pixels[x, y, 0] = max(0, min(255, base_color[0] + noise))
                pixels[x, y, 1] = max(0, min(255, base_color[1] + noise))
                pixels[x, y, 2] = max(0, min(255, base_color[2] + noise))
    del pixels


def create_simple_shadow(base: pygame.Surface, darkness: int = 90, tint: tuple = (0, 0, 0)) -> pygame.Surface:
    """Create a basic shadowed version of a surface."""
    shadowed = base.copy()
    overlay = pygame.Surface(shadowed.get_size(), pygame.SRCALPHA)
    overlay.fill((*tint, darkness))
    shadowed.blit(overlay, (0, 0))
    return shadowed


# ========== TEXTURE GENERATION FUNCTIONS ==========

def create_dirt_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((120, 85, 50))
    add_noise(surf, (120, 85, 50), 25)
    pygame.draw.rect(surf, (90, 60, 30), surf.get_rect(), 2)
    return surf


def create_grass_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill(GRASS_GREEN)
    add_noise(surf, GRASS_GREEN, 15)

    # Add grass tufts
    for _ in range(50):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        tuft_height = random.randint(3, 8)
        for i in range(tuft_height):
            if y + i < size:
                surf.set_at((x, y + i), (40, 140, 40))

    pygame.draw.rect(surf, DARK_GRASS, surf.get_rect(), 2)
    return surf


def create_stone_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((140, 140, 140))
    add_noise(surf, (140, 140, 140), 35)

    # Add cracks
    for _ in range(5):
        x1, y1 = random.randint(0, size), random.randint(0, size)
        x2, y2 = x1 + random.randint(-size // 3, size // 3), y1 + random.randint(-size // 3, size // 3)
        pygame.draw.line(surf, (90, 90, 90), (x1, y1), (x2, y2), 2)

    pygame.draw.rect(surf, (100, 100, 100), surf.get_rect(), 2)
    return surf


def create_wood_log_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill(WOOD_BROWN)
    center = size // 2

    # Annual rings
    for r in range(8, size // 2 - 4, 6):
        pygame.draw.circle(surf, (120, 70, 30), (center, center), r, 2)

    # Heart
    pygame.draw.circle(surf, (100, 50, 20), (center, center), 4)

    add_noise(surf, WOOD_BROWN, 18)
    pygame.draw.rect(surf, (100, 60, 30), surf.get_rect(), 2)
    return surf


def create_brick_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill(BRICK_RED)

    brick_w = size // 5
    brick_h = size // 8

    for row in range(8):
        offset = brick_w // 2 if row % 2 else 0
        for col in range(offset, size, brick_w * 2):
            rect = pygame.Rect(col, row * brick_h, brick_w - 2, brick_h - 2)
            pygame.draw.rect(surf, (140, 40, 30), rect)
            pygame.draw.rect(surf, (200, 80, 60), rect, 1)

    add_noise(surf, BRICK_RED, 12)
    pygame.draw.rect(surf, (100, 30, 20), surf.get_rect(), 2)
    return surf


def create_leaves_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill(LEAF_GREEN)

    # Create leaf clusters
    for _ in range(80):
        x = random.randint(4, size - 4)
        y = random.randint(4, size - 4)
        r = random.randint(6, 12)
        pygame.draw.circle(surf, (40, 140, 40), (x, y), r)
        pygame.draw.circle(surf, (60, 160, 60), (x, y), r - 3)

    add_noise(surf, LEAF_GREEN, 30)
    pygame.draw.rect(surf, (20, 100, 20), surf.get_rect(), 3)
    return surf


def create_sand_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill(SAND_YELLOW)

    # Sand grains
    for _ in range(300):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        brightness = random.randint(-30, 30)
        color = (SAND_YELLOW[0] + brightness, SAND_YELLOW[1] + brightness // 2, SAND_YELLOW[2] - brightness // 3)
        surf.set_at((x, y), color)

    add_noise(surf, SAND_YELLOW, 20)
    pygame.draw.rect(surf, (150, 130, 80), surf.get_rect(), 2)
    return surf


def create_water_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)

    # Semi-transparent water
    for x in range(size):
        for y in range(size):
            wave = math.sin(x * 0.3) * 20 + math.cos(y * 0.3) * 15
            r = min(255, WATER_INDIGO[0] + int(wave))
            g = min(255, WATER_INDIGO[1] + int(wave * 0.8))
            b = min(255, WATER_INDIGO[2] + int(wave * 0.5))
            surf.set_at((x, y), (r, g, b, 180))

    pygame.draw.rect(surf, (20, 60, 100), surf.get_rect(), 2)
    return surf


def create_snow_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((255, 255, 255))

    # Add subtle blue tint
    for x in range(size):
        for y in range(size):
            if random.random() < 0.3:
                surf.set_at((x, y), (240, 248, 255))

    add_noise(surf, (255, 255, 255), 10)
    pygame.draw.rect(surf, (200, 220, 240), surf.get_rect(), 2)
    return surf


def create_snow_grass_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((200, 220, 240))

    # Snow overlay
    for _ in range(200):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        surf.set_at((x, y), (255, 255, 255))

    add_noise(surf, (200, 220, 240), 15)
    pygame.draw.rect(surf, (180, 200, 220), surf.get_rect(), 2)
    return surf


def create_obsidian_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((35, 15, 55))

    # Purple/black veins
    for _ in range(30):
        x1 = random.randint(0, size)
        y1 = random.randint(0, size)
        x2 = x1 + random.randint(-15, 15)
        y2 = y1 + random.randint(-15, 15)
        pygame.draw.line(surf, (100, 50, 150), (x1, y1), (x2, y2), random.randint(1, 3))

    # Glowing spots
    for _ in range(20):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        pygame.draw.circle(surf, (200, 100, 200, 100), (x, y), random.randint(2, 4))

    add_noise(surf, (35, 15, 55), 25)
    pygame.draw.rect(surf, (20, 5, 35), surf.get_rect(), 3)
    return surf


def create_lava_animation(size: int, num_frames: int = 8) -> List[pygame.Surface]:
    frames = []
    for frame in range(num_frames):
        surf = pygame.Surface((size, size), pygame.SRCALPHA)

        # Base lava color
        base_r = 255
        base_g = random.randint(80, 120)
        base_b = random.randint(20, 60)

        for x in range(size):
            for y in range(size):
                wave = math.sin(x * 0.3 + frame * 0.5) * math.cos(y * 0.3) * 30
                r = min(255, base_r + int(wave))
                g = max(50, base_g + int(wave * 0.5))
                b = max(10, base_b + int(wave * 0.3))
                surf.set_at((x, y), (r, g, b, 255))

        # Lava bubbles
        for _ in range(30):
            x = random.randint(0, size - 1)
            y = random.randint(0, size - 1)
            r = random.randint(2, 6)
            pygame.draw.circle(surf, (255, 200, 100, 150), (x, y), r)

        pygame.draw.rect(surf, (180, 60, 20), surf.get_rect(), 2)
        frames.append(surf)

    return frames


def create_quicksand_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    base_color = (160, 140, 100)
    surf.fill(base_color)

    # Swirling pattern
    for _ in range(400):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        variation = random.randint(-40, 40)
        r = min(255, max(0, base_color[0] + variation))
        g = min(255, max(0, base_color[1] + variation // 2))
        b = min(255, max(0, base_color[2] + variation // 3))
        surf.set_at((x, y), (r, g, b))

    pygame.draw.rect(surf, (120, 100, 70), surf.get_rect(), 2)
    return surf


def create_stone_brick_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((150, 150, 155))

    brick_w = size // 4
    brick_h = size // 4

    for row in range(4):
        for col in range(4):
            rect = pygame.Rect(col * brick_w + 2, row * brick_h + 2, brick_w - 4, brick_h - 4)
            pygame.draw.rect(surf, (130, 130, 135), rect)
            pygame.draw.rect(surf, (100, 100, 105), rect, 1)

    add_noise(surf, (150, 150, 155), 10)
    return surf


def create_ladder_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((0, 0, 0, 0))  # Transparent

    # Vertical rails
    pygame.draw.line(surf, WOOD_BROWN, (8, 0), (8, size), 4)
    pygame.draw.line(surf, WOOD_BROWN, (size - 8, 0), (size - 8, size), 4)

    # Horizontal rungs
    for y in range(8, size - 8, size // 6):
        pygame.draw.line(surf, WOOD_BROWN, (8, y), (size - 8, y), 5)
        pygame.draw.line(surf, (100, 60, 20), (8, y + 1), (size - 8, y + 1), 2)

    return surf


def create_sandstone_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((210, 190, 140))

    # Sandstone texture
    for _ in range(200):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        variation = random.randint(-15, 15)
        surf.set_at((x, y), (210 + variation, 190 + variation, 140 + variation // 2))

    pygame.draw.rect(surf, (180, 160, 110), surf.get_rect(), 2)
    return surf


def create_gunpowder_ore_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((100, 100, 110))

    # Dark specks (gunpowder)
    for _ in range(100):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        pygame.draw.circle(surf, (30, 30, 30), (x, y), random.randint(1, 3))

    add_noise(surf, (100, 100, 110), 15)
    pygame.draw.rect(surf, (70, 70, 80), surf.get_rect(), 2)
    return surf


def create_gold_block_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((255, 215, 0))

    # Metallic shine
    for x in range(size):
        for y in range(size):
            shine = math.sin(x * 0.2) * math.cos(y * 0.2) * 40
            r = min(255, 255 + int(shine))
            g = min(255, 215 + int(shine))
            b = min(255, 0 + int(shine))
            surf.set_at((x, y), (r, g, b))

    pygame.draw.rect(surf, (200, 170, 0), surf.get_rect(), 3)
    return surf


def create_iron_block_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((200, 210, 220))

    # Metallic pattern
    for _ in range(50):
        x1 = random.randint(0, size)
        y1 = random.randint(0, size)
        x2 = x1 + random.randint(-10, 10)
        y2 = y1 + random.randint(-10, 10)
        pygame.draw.line(surf, (170, 180, 190), (x1, y1), (x2, y2), 2)

    pygame.draw.rect(surf, (150, 160, 170), surf.get_rect(), 3)
    return surf


def create_diamond_block_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((100, 200, 255))

    # Diamond shine
    for x in range(size):
        for y in range(size):
            sparkle = math.sin(x * 0.3 + y * 0.3) * 50
            r = min(255, 100 + int(sparkle))
            g = min(255, 200 + int(sparkle))
            b = 255
            surf.set_at((x, y), (r, g, b, 200))

    pygame.draw.rect(surf, (50, 150, 205), surf.get_rect(), 3)
    return surf


def create_melon_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((80, 150, 60))

    # Melon stripes
    for i in range(3):
        y = size // 4 + i * (size // 4)
        pygame.draw.line(surf, (60, 120, 40), (0, y), (size, y), 3)

    add_noise(surf, (80, 150, 60), 15)
    return surf


def create_pumpkin_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((255, 140, 40))

    # Pumpkin ridges
    for x in range(0, size, size // 5):
        pygame.draw.line(surf, (240, 120, 30), (x, 0), (x, size), 2)

    # Stem
    pygame.draw.rect(surf, (60, 100, 40), (size // 2 - 4, 0, 8, 8))

    add_noise(surf, (255, 140, 40), 12)
    return surf


def create_watermelon_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((60, 130, 50))

    # Dark green stripes
    for i in range(4):
        x = i * (size // 4)
        pygame.draw.line(surf, (40, 90, 30), (x, 0), (x + size // 8, size), 4)

    return surf


def create_pineapple_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((255, 180, 40))

    # Diamond pattern
    for x in range(0, size, 4):
        for y in range(0, size, 4):
            if (x + y) % 8 == 0:
                pygame.draw.circle(surf, (200, 140, 20), (x, y), 2)

    # Leaves
    pygame.draw.polygon(surf, (40, 140, 40), [(size // 2, 0), (size // 2 - 6, 6), (size // 2 + 6, 6)])

    return surf


def create_coconut_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.circle(surf, (101, 67, 33), (size // 2, size // 2), size // 2 - 2)
    pygame.draw.circle(surf, (80, 50, 25), (size // 2, size // 2), size // 2 - 2, 2)

    # Three dark "eyes"
    for x in [size // 3, size // 2, 2 * size // 3]:
        pygame.draw.circle(surf, (60, 40, 20), (x, size // 3), 2)

    return surf


def create_bush_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)

    # Bushy circles
    for _ in range(5):
        x = random.randint(size // 4, 3 * size // 4)
        y = random.randint(size // 4, 3 * size // 4)
        r = random.randint(size // 4, size // 2)
        pygame.draw.circle(surf, (40, 120, 40), (x, y), r)
        pygame.draw.circle(surf, (50, 140, 50), (x, y), r - 2)

    return surf


def create_cactus_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((60, 100, 40))

    # Cactus ridges
    for x in range(0, size, 4):
        pygame.draw.line(surf, (40, 80, 30), (x, 0), (x, size), 1)

    # Spines
    for _ in range(20):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        if random.random() < 0.5:
            pygame.draw.line(surf, (200, 200, 100), (x, y), (x + random.randint(-3, 3), y + random.randint(-3, 3)), 1)

    return surf


def create_gravel_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((140, 140, 135))

    # Small pebbles
    for _ in range(100):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        r = random.randint(1, 3)
        pygame.draw.circle(surf, (120, 120, 115), (x, y), r)

    return surf


def create_sponge_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((220, 200, 80))

    # Pores
    for _ in range(60):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        r = random.randint(1, 3)
        pygame.draw.circle(surf, (180, 160, 60), (x, y), r)

    pygame.draw.rect(surf, (200, 180, 60), surf.get_rect(), 2)
    return surf


def create_dark_sponge_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((100, 80, 40))

    # Soaked pores
    for _ in range(50):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        r = random.randint(1, 3)
        pygame.draw.circle(surf, (60, 50, 30), (x, y), r)

    pygame.draw.rect(surf, (80, 60, 30), surf.get_rect(), 2)
    return surf


def create_chest_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill(WOOD_BROWN)

    # Chest latch
    pygame.draw.rect(surf, (200, 180, 100), (size // 2 - 6, size // 2 - 3, 12, 6))

    # Chest straps
    pygame.draw.line(surf, (100, 70, 40), (0, size // 3), (size, size // 3), 3)
    pygame.draw.line(surf, (100, 70, 40), (0, 2 * size // 3), (size, 2 * size // 3), 3)

    pygame.draw.rect(surf, (100, 70, 40), surf.get_rect(), 3)
    return surf


def create_crafting_table_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((180, 140, 90))

    # Crafting grid
    grid_size = size // 3
    for x in range(3):
        for y in range(3):
            rect = pygame.Rect(x * grid_size + 2, y * grid_size + 2, grid_size - 4, grid_size - 4)
            pygame.draw.rect(surf, (150, 110, 70), rect)
            pygame.draw.rect(surf, (200, 160, 110), rect, 1)

    return surf


def create_furnace_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((100, 100, 110))

    # Furnace opening
    pygame.draw.rect(surf, (30, 30, 30), (size // 3, size // 3, size // 3, size // 3))

    # Fire glow
    for _ in range(20):
        x = random.randint(size // 3, 2 * size // 3)
        y = random.randint(size // 3, 2 * size // 3)
        pygame.draw.circle(surf, (255, 100, 0, 100), (x, y), 2)

    pygame.draw.rect(surf, (80, 80, 90), surf.get_rect(), 3)
    return surf


def create_torch_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((0, 0, 0, 0))

    # Stick
    pygame.draw.rect(surf, WOOD_BROWN, (size // 2 - 3, size // 2, 6, size // 2))

    # Flame
    points = [(size // 2, 2), (size // 2 + 6, size // 3), (size // 2, 2 * size // 3), (size // 2 - 6, size // 3)]
    pygame.draw.polygon(surf, (255, 100, 0), points)
    pygame.draw.polygon(surf, (255, 200, 50), [(size // 2, 4), (size // 2 + 3, size // 3), (size // 2, size // 3 + 4),
                                               (size // 2 - 3, size // 3)])

    return surf


def create_fireplace_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((100, 80, 70))

    # Fireplace opening
    pygame.draw.rect(surf, (30, 30, 30), (size // 4, size // 2, size // 2, size // 3))

    # Fire
    pygame.draw.polygon(surf, (255, 80, 0),
                        [(size // 2, size // 2), (size // 2 + 8, 2 * size // 3), (size // 2 - 8, 2 * size // 3)])
    pygame.draw.polygon(surf, (255, 200, 50), [(size // 2, size // 2 + 4), (size // 2 + 4, 2 * size // 3 - 2),
                                               (size // 2 - 4, 2 * size // 3 - 2)])

    # Mantle
    pygame.draw.rect(surf, (80, 60, 50), (0, size // 2 - 4, size, 4))

    return surf


def create_mushroom_surface(size: int, cap_color: tuple, spot_color: tuple) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)

    # Stem
    pygame.draw.rect(surf, (240, 240, 220), (size // 2 - 3, size // 2, 6, size // 3))

    # Cap
    pygame.draw.ellipse(surf, cap_color, (2, size // 3, size - 4, size // 3))

    # Spots
    for _ in range(8):
        x = random.randint(size // 4, 3 * size // 4)
        y = random.randint(size // 3, size // 2)
        pygame.draw.circle(surf, spot_color, (x, y), random.randint(2, 4))

    return surf


def create_sunflower_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)

    # Stem
    pygame.draw.line(surf, (60, 140, 60), (size // 2, 2 * size // 3), (size // 2, size), 4)

    # Petals
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        x = size // 2 + int(math.cos(rad) * size // 3)
        y = size // 3 + int(math.sin(rad) * size // 4)
        pygame.draw.ellipse(surf, (255, 200, 50), (x - 4, y - 6, 8, 12))

    # Center
    pygame.draw.circle(surf, (100, 60, 30), (size // 2, size // 3), size // 6)

    return surf


def create_marine_shell_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)

    # Shell spiral
    center = size // 2
    for r in range(2, size // 2, 4):
        for angle in range(0, 360, 45):
            rad = math.radians(angle)
            x = center + int(math.cos(rad) * r)
            y = center + int(math.sin(rad) * r * 0.6)
            pygame.draw.circle(surf, (200, 180, 140), (x, y), 2)

    pygame.draw.ellipse(surf, (180, 160, 120), (center - size // 4, center - size // 6, size // 2, size // 3))

    return surf


def create_small_stone_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)

    # Small irregular rock
    points = []
    center = size // 2
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        r = size // 3 + random.randint(-3, 3)
        x = center + int(math.cos(rad) * r)
        y = center + int(math.sin(rad) * r)
        points.append((x, y))

    pygame.draw.polygon(surf, (130, 130, 140), points)
    pygame.draw.polygon(surf, (100, 100, 110), points, 1)

    return surf


# ========== MAIN TEXTURE GENERATION FUNCTION ==========

def create_block_textures(size: int = VISUAL_SIZE_BASE, generate_shadows: bool = True) -> None:
    """Generate all block textures and store them in the global dictionaries."""
    global block_surfaces, shadowed_block_surfaces, underground_shadowed_surfaces, lava_frames

    block_surfaces.clear()
    shadowed_block_surfaces.clear()
    underground_shadowed_surfaces.clear()

    # Generate lava animation frames
    lava_frames = create_lava_animation(size, 8)

    # Basic blocks
    block_surfaces[DIRT] = create_dirt_surface(size)
    block_surfaces[GRASS] = create_grass_surface(size)
    block_surfaces[STONE] = create_stone_surface(size)
    block_surfaces[WOOD_LOG] = create_wood_log_surface(size)
    block_surfaces[BRICK] = create_brick_surface(size)
    block_surfaces[LEAVES] = create_leaves_surface(size)
    block_surfaces[SAND] = create_sand_surface(size)
    block_surfaces[WATER] = create_water_surface(size)

    # Additional basic blocks
    block_surfaces[CYAN_BLOCK] = create_simple_block_surface(size, CYAN)
    block_surfaces[GLASS] = create_glass_surface(size)
    block_surfaces[WOOD_PLANKS] = create_wood_planks_surface(size)
    block_surfaces[BEDROCK] = create_bedrock_surface(size)
    block_surfaces[DARK_STONE] = create_dark_stone_surface(size)
    block_surfaces[COBBLESTONE] = create_cobblestone_surface(size)

    # Ores
    block_surfaces[IRON_ORE] = create_iron_ore_surface(size)
    block_surfaces[COAL_ORE] = create_coal_ore_surface(size)
    block_surfaces[DIAMOND_ORE] = create_diamond_ore_surface(size)
    block_surfaces[GOLD_ORE] = create_gold_ore_surface(size)
    block_surfaces[COPPER_ORE] = create_copper_ore_surface(size)
    block_surfaces[LAPIS_ORE] = create_lapis_ore_surface(size)
    block_surfaces[SALT] = create_salt_surface(size)
    block_surfaces[GUNPOWDER_ORE] = create_gunpowder_ore_surface(size)

    # Biome blocks
    block_surfaces[SNOW] = create_snow_surface(size)
    block_surfaces[SNOW_GRASS] = create_snow_grass_surface(size)
    block_surfaces[SANDSTONE] = create_sandstone_surface(size)

    # Special blocks
    block_surfaces[OBSIDIAN] = create_obsidian_surface(size)
    block_surfaces[LAVA] = lava_frames[0]  # Start with first frame
    block_surfaces[QUICKSAND] = create_quicksand_surface(size)
    block_surfaces[STONE_BRICK] = create_stone_brick_surface(size)
    block_surfaces[LADDER] = create_ladder_surface(size)
    block_surfaces[FIREPLACE] = create_fireplace_surface(size)
    block_surfaces[CHEST] = create_chest_surface(size)
    block_surfaces[CRAFTING_TABLE] = create_crafting_table_surface(size)
    block_surfaces[FURNACE] = create_furnace_surface(size)
    block_surfaces[TORCH] = create_torch_surface(size)

    # Mineral blocks
    block_surfaces[GOLD_BLOCK] = create_gold_block_surface(size)
    block_surfaces[IRON_BLOCK] = create_iron_block_surface(size)
    block_surfaces[DIAMOND_BLOCK] = create_diamond_block_surface(size)

    # Plants/Food
    block_surfaces[MELON] = create_melon_surface(size)
    block_surfaces[PUMPKIN] = create_pumpkin_surface(size)
    block_surfaces[WATERMELON] = create_watermelon_surface(size)
    block_surfaces[PINEAPPLE] = create_pineapple_surface(size)
    block_surfaces[COCONUT] = create_coconut_surface(size)
    block_surfaces[BUSH] = create_bush_surface(size)
    block_surfaces[CACTUS] = create_cactus_surface(size)
    block_surfaces[GRAVEL] = create_gravel_surface(size)
    block_surfaces[SUNFLOWER] = create_sunflower_surface(size)
    block_surfaces[MARINE_SHELL] = create_marine_shell_surface(size)
    block_surfaces[SMALL_STONE] = create_small_stone_surface(size)

    # Sponge
    block_surfaces[SPONGE] = create_sponge_surface(size)
    block_surfaces[DARK_SPONGE] = create_dark_sponge_surface(size)

    # Mushrooms
    block_surfaces[MUSHROOM_RED] = create_mushroom_surface(size, (200, 50, 50), (255, 100, 100))
    block_surfaces[MUSHROOM_GRAY] = create_mushroom_surface(size, (120, 120, 130), (160, 160, 170))
    block_surfaces[MUSHROOM_BROWN] = create_mushroom_surface(size, (139, 69, 19), (180, 100, 50))
    block_surfaces[MUSHROOM_BLUE] = create_mushroom_surface(size, (50, 50, 200), (100, 100, 255))

    # Fallback for unknown IDs
    fallback = pygame.Surface((size, size), pygame.SRCALPHA)
    fallback.fill((160, 100, 160))
    pygame.draw.rect(fallback, (120, 60, 120), fallback.get_rect(), 4)
    block_surfaces[0] = fallback

    # Generate shadow variants
    if generate_shadows:
        for block_id, base_surf in block_surfaces.items():
            shadowed_block_surfaces[block_id] = create_simple_shadow(base_surf, 100)
            underground_shadowed_surfaces[block_id] = create_simple_shadow(base_surf, 160, (10, 10, 40))

    print(f"✅ Generated {len(block_surfaces)} block textures")


# Helper functions for missing textures
def create_simple_block_surface(size: int, color: tuple) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill(color)
    add_noise(surf, color, 15)
    pygame.draw.rect(surf, tuple(max(0, c - 30) for c in color), surf.get_rect(), 2)
    return surf


def create_glass_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((200, 230, 255, 100))
    pygame.draw.rect(surf, (150, 200, 255, 150), surf.get_rect(), 2)
    for i in range(0, size, 4):
        pygame.draw.line(surf, (255, 255, 255, 80), (i, 0), (size, size - i), 1)
    return surf


def create_wood_planks_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((180, 140, 90))
    for y in range(0, size, size // 4):
        pygame.draw.line(surf, (140, 100, 60), (0, y), (size, y), 2)
    add_noise(surf, (180, 140, 90), 12)
    return surf


def create_bedrock_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((60, 60, 70))
    for _ in range(100):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        surf.set_at((x, y), (40, 40, 50))
    pygame.draw.rect(surf, (40, 40, 50), surf.get_rect(), 2)
    return surf


def create_dark_stone_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((90, 90, 100))
    add_noise(surf, (90, 90, 100), 20)
    pygame.draw.rect(surf, (70, 70, 80), surf.get_rect(), 2)
    return surf


def create_cobblestone_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((110, 110, 115))
    for _ in range(30):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        r = random.randint(4, 8)
        pygame.draw.circle(surf, (100, 100, 105), (x, y), r)
    return surf


def create_iron_ore_surface(size: int) -> pygame.Surface:
    surf = create_stone_surface(size)
    for _ in range(30):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        pygame.draw.circle(surf, (200, 180, 100), (x, y), 3)
    return surf


def create_coal_ore_surface(size: int) -> pygame.Surface:
    surf = create_stone_surface(size)
    for _ in range(40):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        pygame.draw.circle(surf, (30, 30, 30), (x, y), 2)
    return surf


def create_diamond_ore_surface(size: int) -> pygame.Surface:
    surf = create_stone_surface(size)
    for _ in range(15):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        pygame.draw.circle(surf, (100, 200, 255), (x, y), 2)
    return surf


def create_gold_ore_surface(size: int) -> pygame.Surface:
    surf = create_stone_surface(size)
    for _ in range(20):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        pygame.draw.circle(surf, (255, 215, 0), (x, y), 2)
    return surf


def create_copper_ore_surface(size: int) -> pygame.Surface:
    surf = create_stone_surface(size)
    for _ in range(25):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        pygame.draw.circle(surf, (200, 120, 60), (x, y), 3)
    return surf


def create_lapis_ore_surface(size: int) -> pygame.Surface:
    surf = create_stone_surface(size)
    for _ in range(20):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        pygame.draw.circle(surf, (50, 80, 200), (x, y), 3)
    return surf


def create_salt_surface(size: int) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((240, 240, 250))
    add_noise(surf, (240, 240, 250), 10)
    return surf


def update_lava_animation(dt: float) -> None:
    """Update lava animation frame - call this in main loop"""
    global current_lava_frame, lava_animation_timer, lava_frames

    if not lava_frames:
        return

    lava_animation_timer += dt
    if lava_animation_timer >= LAVA_ANIMATION_SPEED:
        lava_animation_timer = 0
        current_lava_frame = (current_lava_frame + 1) % len(lava_frames)
        block_surfaces[LAVA] = lava_frames[current_lava_frame]