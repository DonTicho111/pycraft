# config.py
from typing import Any

import pygame
import math

# Screen
WIDTH, HEIGHT = 800, 600

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRASS_GREEN = (60, 180, 75)
DARK_GRASS = (40, 120, 50)
WOOD_BROWN = (139, 90, 43)
BRICK_RED = (180, 50, 40)
LEAF_GREEN = (34, 139, 34)
SAND_YELLOW = (194, 178, 128)
CYAN = (0, 180, 200)
WATER_INDIGO = (30, 60, 120)

# World / Grid
BASE_CELL_SIZE = 16
PLAYER_RADIUS = 5
VISUAL_SIZE_BASE = int(BASE_CELL_SIZE * 1.3)
PLAYER_HEIGHT_LAYERS = 2
MAX_LAYER = 64
LAYER_PIXEL_HEIGHT = 8
CHUNK_SIZE_X = CHUNK_SIZE_Y = CHUNK_SIZE_Z = 8

# Movement & Physics
BASE_SPEED = 0.2
JUMP_VELOCITY = 100
GRAVITY = 490
COYOTE_TIME = 0.1

# Interaction
PLACE_SPEED = DESTROY_SPEED = 0.25
MIN_SELECTOR_RELATIVE = -2

# Camera / Zoom
DEFAULT_ZOOM = zoom = 3.0
ZOOM_STEP = zoom_step = 1.25
MIN_ZOOM = min_zoom = 1.0
MAX_ZOOM = max_zoom = 100.0
ROT_SPEED = math.radians(90)

# UI
HOTBAR_SLOTS = 9
HOTBAR_SLOT_WIDTH = HOTBAR_SLOT_HEIGHT = 64
HOTBAR_PADDING = 8
HOTBAR_BG_HEIGHT = 84
HOTBAR_WIDTH = HOTBAR_SLOTS * HOTBAR_SLOT_WIDTH + (HOTBAR_SLOTS + 1) * HOTBAR_PADDING
HOTBAR_X = (WIDTH - HOTBAR_WIDTH) // 2
HOTBAR_Y = HEIGHT - HOTBAR_BG_HEIGHT - 20

INVENTORY_ROWS = INVENTORY_COLS = 5
INVENTORY_CELL_SIZE = 64
INVENTORY_PADDING = 20

# Fonts
FONT = None
FONT_SMALL = None

# Other
DEPTH_SCALE_STEP = 0.04
MIN_DEPTH_SCALE = 0.55
VISUAL_LAYER_LERP_SPEED = 8.0
SELECTOR_MOVE_INTERVAL = 0.5
# config.py — lazy initialization
# config.py — only these (no font creation here!)

FONT_FAMILY = "consolas"
FONT_SIZE_NORMAL = 24
FONT_SIZE_SMALL = 20
FONT_BOLD = True

# ... all your other constants ...
FONT = None
FONT_SMALL = None

def init_fonts():
    global FONT, FONT_SMALL
    if FONT is None:
        FONT = pygame.font.SysFont("consolas", 24, bold=True)
        FONT_SMALL = pygame.font.SysFont("consolas", 20, bold=True)