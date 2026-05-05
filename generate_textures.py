import pygame
import os
import math
import random

pygame.init()

# Constants
TEXTURE_SIZE = 8  # 8x8 textures (changed from 32)
OUTPUT_DIR = "pngs"
BLOCK_IDS = range(1, 57)  # 1-56 blocks

# Colors (matching your game)
GRASS_GREEN = (60, 180, 75)
DARK_GRASS = (40, 120, 50)
WOOD_BROWN = (139, 90, 43)
BRICK_RED = (180, 50, 40)
LEAF_GREEN = (34, 139, 34)
SAND_YELLOW = (194, 178, 128)
CYAN = (0, 180, 200)
WATER_INDIGO = (30, 60, 120)
DIRT_BROWN = (120, 85, 50)
STONE_GRAY = (140, 140, 140)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


def create_directory():
    """Create pngs directory if it doesn't exist"""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Created directory: {OUTPUT_DIR}")


def add_noise(surface, intensity=5):
    """Add noise to texture (reduced intensity for 8x8)"""
    w, h = surface.get_size()
    for x in range(w):
        for y in range(h):
            color = surface.get_at((x, y))
            if color.a > 0:
                noise = random.randint(-intensity, intensity)
                r = max(0, min(255, color[0] + noise))
                g = max(0, min(255, color[1] + noise))
                b = max(0, min(255, color[2] + noise))
                surface.set_at((x, y), (r, g, b, color[3]))


def create_dirt_texture():
    """Create dirt block texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    # Fill base color
    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            # Create pattern
            if (x + y) % 2 == 0:
                surf.set_at((x, y), DIRT_BROWN)
            else:
                surf.set_at((x, y), (DIRT_BROWN[0] - 15, DIRT_BROWN[1] - 10, DIRT_BROWN[2] - 5))

    # Add a few darker spots
    for _ in range(8):
        x = random.randint(0, TEXTURE_SIZE - 1)
        y = random.randint(0, TEXTURE_SIZE - 1)
        surf.set_at((x, y), (80, 50, 25))

    return surf


def create_grass_texture():
    """Create grass block texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    # Base grass
    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            if y > 5:  # Bottom 2 rows are dirt
                surf.set_at((x, y), DIRT_BROWN)
            else:
                # Grass gradient
                if (x + y) % 3 == 0:
                    surf.set_at((x, y), (GRASS_GREEN[0] - 10, GRASS_GREEN[1] - 5, GRASS_GREEN[2] - 10))
                else:
                    surf.set_at((x, y), GRASS_GREEN)

    # Add grass tufts on top
    for x in range(TEXTURE_SIZE):
        if random.random() > 0.5:
            surf.set_at((x, 0), (80, 200, 70))
            if x > 0 and random.random() > 0.7:
                surf.set_at((x - 1, 0), (70, 180, 60))
            if x < TEXTURE_SIZE - 1 and random.random() > 0.7:
                surf.set_at((x + 1, 0), (70, 180, 60))

    return surf


def create_stone_texture():
    """Create stone block texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    # Base stone
    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            noise = random.randint(-30, 30)
            v = max(100, min(170, STONE_GRAY[0] + noise))
            surf.set_at((x, y), (v, v, v))

    # Add cracks
    for _ in range(3):
        x1 = random.randint(0, TEXTURE_SIZE - 1)
        y1 = random.randint(0, TEXTURE_SIZE - 1)
        x2 = x1 + random.randint(-2, 2)
        y2 = y1 + random.randint(-2, 2)
        pygame.draw.line(surf, (80, 80, 80), (x1, y1), (x2, y2), 1)

    return surf


def create_wood_texture():
    """Create wood log texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    # Fill with wood color
    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            surf.set_at((x, y), WOOD_BROWN)

    # Draw rings
    center = TEXTURE_SIZE // 2
    ring_sizes = [2, 3]
    for r in ring_sizes:
        for angle in range(0, 360, 45):
            rad = math.radians(angle)
            x = int(center + r * math.cos(rad))
            y = int(center + r * math.sin(rad))
            if 0 <= x < TEXTURE_SIZE and 0 <= y < TEXTURE_SIZE:
                surf.set_at((x, y), (100, 60, 20))

    # Center dot
    surf.set_at((center, center), (90, 50, 15))

    return surf


def create_brick_texture():
    """Create brick block texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    # Brick pattern for 8x8
    brick_pattern = [
        [1, 1, 0, 0, 1, 1, 0, 0],
        [1, 1, 0, 0, 1, 1, 0, 0],
        [0, 0, 1, 1, 0, 0, 1, 1],
        [0, 0, 1, 1, 0, 0, 1, 1],
        [1, 1, 0, 0, 1, 1, 0, 0],
        [1, 1, 0, 0, 1, 1, 0, 0],
        [0, 0, 1, 1, 0, 0, 1, 1],
        [0, 0, 1, 1, 0, 0, 1, 1]
    ]

    for y in range(TEXTURE_SIZE):
        for x in range(TEXTURE_SIZE):
            if brick_pattern[y][x]:
                surf.set_at((x, y), BRICK_RED)
            else:
                surf.set_at((x, y), (140, 40, 30))

    return surf


def create_leaves_texture():
    """Create leaves block texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    # Leaf pattern
    leaf_pattern = [
        [0, 1, 1, 1, 1, 1, 1, 0],
        [1, 1, 0, 1, 1, 0, 1, 1],
        [1, 0, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 0, 0, 1, 1, 1],
        [1, 1, 0, 1, 1, 0, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1],
        [0, 1, 1, 1, 1, 1, 1, 0]
    ]

    for y in range(TEXTURE_SIZE):
        for x in range(TEXTURE_SIZE):
            if leaf_pattern[y][x]:
                if (x + y) % 3 == 0:
                    surf.set_at((x, y), (20, 100, 20))
                else:
                    surf.set_at((x, y), LEAF_GREEN)
            else:
                surf.set_at((x, y), (0, 0, 0, 0))  # Transparent

    return surf


def create_sand_texture():
    """Create sand block texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            # Add grain variation
            grain = random.randint(-20, 20)
            r = max(150, min(220, SAND_YELLOW[0] + grain))
            g = max(130, min(200, SAND_YELLOW[1] + grain // 2))
            b = max(80, min(150, SAND_YELLOW[2] - grain))
            surf.set_at((x, y), (r, g, b))

    # Add a few darker spots
    for _ in range(5):
        x = random.randint(0, TEXTURE_SIZE - 1)
        y = random.randint(0, TEXTURE_SIZE - 1)
        surf.set_at((x, y), (150, 130, 80))

    return surf


def create_water_texture():
    """Create water block texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)
    water_alpha = 200

    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            # Create wave pattern
            wave = math.sin((x + y) * 0.8) * 15
            r = max(0, min(255, WATER_INDIGO[0] + int(wave)))
            g = max(0, min(255, WATER_INDIGO[1] + int(wave + 10)))
            b = max(0, min(255, WATER_INDIGO[2] + int(wave + 20)))
            surf.set_at((x, y), (r, g, b, water_alpha))

    return surf


def create_glass_texture():
    """Create glass block texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    # Semi-transparent with diagonal lines
    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            if x == y or x + y == TEXTURE_SIZE - 1:
                surf.set_at((x, y), (220, 240, 255, 200))
            else:
                surf.set_at((x, y), (180, 220, 255, 80))

    return surf


def create_bedrock_texture():
    """Create bedrock texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            noise = random.randint(-20, 20)
            v = max(30, min(70, 50 + noise))
            surf.set_at((x, y), (v, v, v + 5))

    return surf


def create_wood_planks_texture():
    """Create wood planks texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    for y in range(TEXTURE_SIZE):
        for x in range(TEXTURE_SIZE):
            surf.set_at((x, y), (180, 140, 90))

    # Draw horizontal lines
    for y in [2, 5]:
        for x in range(TEXTURE_SIZE):
            surf.set_at((x, y), (140, 100, 50))

    # Draw vertical line
    for y in range(TEXTURE_SIZE):
        surf.set_at((3, y), (160, 120, 70))

    return surf


def create_ore_texture(base_color, spot_color, spot_count=8):
    """Generic ore texture generator for 8x8"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    # Fill base color
    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            surf.set_at((x, y), base_color)

    # Add ore spots
    for _ in range(spot_count):
        x = random.randint(0, TEXTURE_SIZE - 1)
        y = random.randint(0, TEXTURE_SIZE - 1)
        surf.set_at((x, y), spot_color)

    # Add a few more spots for richness
    for _ in range(spot_count // 2):
        x = random.randint(0, TEXTURE_SIZE - 1)
        y = random.randint(0, TEXTURE_SIZE - 1)
        # Make some spots brighter
        brighter = tuple(min(255, c + 30) for c in spot_color)
        surf.set_at((x, y), brighter)

    return surf


def create_torch_texture():
    """Create torch texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    # Clear background
    surf.fill((0, 0, 0, 0))

    # Stick (vertical line)
    for y in range(3, TEXTURE_SIZE):
        surf.set_at((3, y), (130, 80, 40))
        surf.set_at((4, y), (130, 80, 40))

    # Flame
    flame_colors = [(255, 220, 100), (255, 180, 60), (255, 140, 30)]
    for y in range(2):
        for x in range(2, 6):
            if random.random() > 0.3:
                surf.set_at((x, y), flame_colors[y])

    return surf


def create_lava_texture():
    """Create lava texture (8x8)"""
    surf = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE), pygame.SRCALPHA)

    for x in range(TEXTURE_SIZE):
        for y in range(TEXTURE_SIZE):
            # Orange-red base
            if (x + y) % 2 == 0:
                surf.set_at((x, y), (255, 80, 0))
            else:
                surf.set_at((x, y), (255, 120, 0))

    # Add bright spots
    for _ in range(6):
        x = random.randint(0, TEXTURE_SIZE - 1)
        y = random.randint(0, TEXTURE_SIZE - 1)
        surf.set_at((x, y), (255, 200, 100))

    return surf


# Map block IDs to their creation functions
BLOCK_CREATORS = {
    1: create_dirt_texture,
    2: create_grass_texture,
    3: create_stone_texture,
    4: create_wood_texture,
    5: create_brick_texture,
    6: create_leaves_texture,
    7: create_sand_texture,
    8: lambda: create_ore_texture(CYAN, (0, 140, 160), 6),  # Cyan block
    9: create_water_texture,
    10: create_glass_texture,
    11: create_wood_planks_texture,
    12: create_bedrock_texture,
    13: lambda: create_ore_texture((90, 90, 100), (60, 60, 70), 8),  # Dark stone
    14: lambda: create_ore_texture((110, 115, 120), (90, 95, 100), 6),  # Cobblestone
    15: lambda: create_ore_texture((115, 115, 125), (255, 160, 0), 5),  # Iron ore
    16: lambda: create_ore_texture((45, 45, 50), (20, 20, 25), 12),  # Coal ore
    17: lambda: create_ore_texture((95, 100, 115), (0, 180, 255), 4),  # Diamond ore
    19: lambda: create_ore_texture((145, 135, 95), (255, 215, 0), 6),  # Gold ore
    20: create_torch_texture,
    21: lambda: create_ore_texture((135, 95, 75), (200, 120, 60), 7),  # Copper ore
    22: lambda: create_ore_texture((75, 85, 145), (40, 80, 220), 6),  # Lapis ore
    23: lambda: create_ore_texture((225, 225, 235), (200, 200, 210), 8),  # Salt
    25: lambda: create_ore_texture((35, 15, 55), (60, 30, 90), 5),  # Obsidian
    26: lambda: create_ore_texture((75, 80, 90), (220, 225, 255), 6),  # Titanium
    27: create_lava_texture,
    28: lambda: create_ore_texture((95, 115, 85), (180, 240, 100), 6),  # Uranium
    30: lambda: create_ore_texture((15, 10, 10), (255, 80, 0), 5),  # Magma
    31: lambda: create_ore_texture((45, 170, 45), (220, 50, 50), 4),  # Tomato plant
    32: lambda: create_ore_texture((125, 125, 135), (90, 90, 100), 10),  # Gravel
    33: lambda: create_ore_texture((45, 170, 45), (220, 50, 50), 4),  # Jalapeno
}


def generate_all_textures():
    """Generate all block textures and save as PNGs"""
    create_directory()

    print("Generating 8x8 textures...")

    for block_id in BLOCK_IDS:
        # Get creator function or use default stone texture
        creator = BLOCK_CREATORS.get(block_id, create_stone_texture)

        try:
            texture = creator()
            filename = f"block_{block_id:02d}.png"
            filepath = os.path.join(OUTPUT_DIR, filename)
            pygame.image.save(texture, filepath)
            print(f"✓ Generated {filename} (8x8)")
        except Exception as e:
            print(f"✗ Failed to generate block {block_id}: {e}")
            # Create fallback texture
            fallback = pygame.Surface((TEXTURE_SIZE, TEXTURE_SIZE))
            fallback.fill((255, 0, 255))  # Magenta for missing textures
            pygame.image.save(fallback, os.path.join(OUTPUT_DIR, f"block_{block_id:02d}.png"))

    print(f"\n✓ All 8x8 textures saved to '{OUTPUT_DIR}/'")
    print(f"Total blocks generated: {len(BLOCK_IDS)}")


if __name__ == "__main__":
    generate_all_textures()