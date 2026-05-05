# constants.py
"""
Central place for all game constants, IDs, colors, and configuration values.
Import from here in main.py, mobs.py, world_generator.py, etc.
"""

# === Screen & Display ===
WIDTH = 800
HEIGHT = 800
FPS = 60

# === Colors ===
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

# === World & Grid ===
BASE_CELL_SIZE = 16
VISUAL_SIZE_BASE = int(BASE_CELL_SIZE * 1.3)
LAYER_PIXEL_HEIGHT = 8
MAX_LAYER = 64
CHUNK_SIZE_X = 8
CHUNK_SIZE_Y = 8
CHUNK_SIZE_Z = 8

# === Player ===
PLAYER_RADIUS = 5
PLAYER_HEIGHT_LAYERS = 2          # ← as you requested (2 blocks tall hitbox)
BASE_SPEED = 0.2
JUMP_VELOCITY = 100
GRAVITY = 490
COYOTE_TIME = 0.1

# === Camera & Zoom ===
DEFAULT_ZOOM = 3.0
ZOOM_STEP = 1.25
MIN_ZOOM = 1.0
MAX_ZOOM = 100.0
DEPTH_SCALE_STEP = 0.01
MIN_DEPTH_SCALE = 0.55
ROT_SPEED = 1.5708  # ≈ 90° per second in radians

# === Block IDs ===
DIRT = 1
GRASS = 2
STONE = 3
WOOD_LOG = 4
BRICK = 5
LEAVES = 6
SAND = 7
CYAN = 8
WATER = 9
GLASS = 10
WOOD_PLANKS = 11
BEDROCK = 12
DARK_STONE = 13
COBBLESTONE = 14
IRON_ORE = 15
COAL_ORE = 16      # renamed from CARBON_ORE for clarity
DIAMOND_ORE = 17
GOLD_ORE = 19
COPPER_ORE = 21
LAPIS_ORE = 22
SALT = 23
TORCH = 20
OBSIDIAN = 25
TITANIUM_ORE = 26
URANIUM_ORE = 28
MAGMA = 30
TOMATO_PLANT = 31
GRAVEL = 32
JALAPENO = 33
# ... add more as you expand

# === Mob IDs & Properties ===
COW = 100
ZOMBIE = 101

MOBS = {
    COW: {
        'name': 'Cow',
        'health': 10,
        'max_health': 10,
        'speed': 0.8,
        'radius': 6,
        'color': (150, 100, 80),          # brown
        'layer_offset': 0.5,
        'ai': 'passive',
        'damage': 0,
        'drop': [GRASS, DIRT]
    },
    ZOMBIE: {
        'name': 'Zombie',
        'health': 20,
        'max_health': 20,
        'speed': 1.2,
        'radius': 5,
        'color': (80, 120, 80),           # green undead
        'layer_offset': 0.3,
        'ai': 'hostile',
        'damage': 1,
        'drop': [DIRT]
    }
    # Add more mobs here later (sheep, pig, skeleton, etc.)
}

# === Gameplay Settings ===
PLACE_SPEED = 0.25          # seconds per block
DESTROY_SPEED = 0.25
HIT_COOLDOWN = 0.5          # seconds between player hits
DEFAULT_PLAYER_HEALTH = 20

# === World Generation ===
SEA_LEVEL = 32              # raised a bit for deeper oceans
BASE_HEIGHT = 12
LOAD_DISTANCE = 48
CHUNK_LOAD_RADIUS = 5

# === UI ===
HOTBAR_SLOTS = 9
HOTBAR_SLOT_WIDTH = 64
HOTBAR_SLOT_HEIGHT = 64
HOTBAR_PADDING = 8
HOTBAR_BG_HEIGHT = HOTBAR_SLOT_HEIGHT + 20
INVENTORY_ROWS = 5
INVENTORY_COLS = 5
INVENTORY_CELL_SIZE = 64
INVENTORY_PADDING = 20

# === Other ===
SELECTOR_MOVE_INTERVAL = 0.5
MIN_SELECTOR_RELATIVE = -2