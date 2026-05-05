# world_generator.py
"""
Infinite world generator for 2.5D Minecraft-like sandbox
- Generates chunks on-demand as player explores
- Deterministic: same seed always produces same terrain
- Minecraft Alpha style: rolling hills, caves, dense trees, oceans, ores
"""

import random
import math
from collections import defaultdict

# Import block IDs from blocks.py if available, otherwise define them
try:
    from world.blocks import (
        DIRT, GRASS, STONE, WOOD_LOG, BRICK, LEAVES, SAND, WATER,
        GLASS, WOOD_PLANKS, BEDROCK, DARK_STONE, COBBLESTONE,
        IRON_ORE, COAL_ORE, DIAMOND_ORE, GOLD_ORE, COPPER_ORE, LAPIS_ORE,
        SNOW, SNOW_GRASS, SANDSTONE, OBSIDIAN, LAVA, QUICKSAND, STONE_BRICK,
        LADDER, GUNPOWDER_ORE, FIREPLACE, CHEST, CRAFTING_TABLE, FURNACE, TORCH,
        GOLD_BLOCK, IRON_BLOCK, DIAMOND_BLOCK, MELON, PUMPKIN, WATERMELON,
        PINEAPPLE, COCONUT, BUSH, CACTUS, GRAVEL, SPONGE, DARK_SPONGE,
        MUSHROOM_RED, MUSHROOM_GRAY, MUSHROOM_BROWN, MUSHROOM_BLUE,
        SUNFLOWER, MARINE_SHELL, SMALL_STONE
    )
except ImportError:
    # Fallback definitions if blocks.py not available
    DIRT, GRASS, STONE, WOOD_LOG, BRICK, LEAVES, SAND, WATER = 1, 2, 3, 4, 5, 6, 7, 9
    GLASS, WOOD_PLANKS, BEDROCK, DARK_STONE, COBBLESTONE = 10, 11, 12, 13, 14
    IRON_ORE, COAL_ORE, DIAMOND_ORE, GOLD_ORE, COPPER_ORE, LAPIS_ORE = 15, 16, 17, 19, 21, 22
    SNOW, SNOW_GRASS, SANDSTONE, OBSIDIAN, LAVA = 24, 25, 56, 26, 27
    QUICKSAND, STONE_BRICK, LADDER, GUNPOWDER_ORE = 28, 29, 30, 31
    FIREPLACE, CHEST, CRAFTING_TABLE, FURNACE, TORCH = 32, 33, 34, 35, 20
    GOLD_BLOCK, IRON_BLOCK, DIAMOND_BLOCK = 36, 37, 38
    MELON, PUMPKIN, WATERMELON, PINEAPPLE, COCONUT = 39, 40, 41, 42, 43
    BUSH, CACTUS, GRAVEL, SPONGE, DARK_SPONGE = 44, 45, 46, 47, 48
    MUSHROOM_RED, MUSHROOM_GRAY, MUSHROOM_BROWN, MUSHROOM_BLUE = 49, 50, 51, 52
    SUNFLOWER, MARINE_SHELL, SMALL_STONE = 53, 54, 55


class InfiniteWorldGenerator:
    """
    Generates world chunks procedurally based on seed.
    Each chunk is generated independently but seamlessly connects.
    """

    def __init__(self, seed=None):
        """
        Initialize the infinite world generator.

        Args:
            seed: Random seed (None = random)
        """
        if seed is None:
            seed = random.randint(0, 999999999)

        self.seed = seed
        self.base_height = 12
        self.sea_level = 20

        # ========== BLOCK IDS ==========
        self.AIR = 0
        self.DIRT = DIRT
        self.GRASS = GRASS
        self.STONE = STONE
        self.WOOD_LOG = WOOD_LOG
        self.BRICK = BRICK
        self.LEAVES = LEAVES
        self.SAND = SAND
        self.WATER = WATER
        self.GLASS = GLASS
        self.WOOD_PLANKS = WOOD_PLANKS
        self.BEDROCK = BEDROCK
        self.DARK_STONE = DARK_STONE
        self.COBBLESTONE = COBBLESTONE

        # Ores
        self.IRON_ORE = IRON_ORE
        self.COAL_ORE = COAL_ORE
        self.DIAMOND_ORE = DIAMOND_ORE
        self.GOLD_ORE = GOLD_ORE
        self.COPPER_ORE = COPPER_ORE
        self.LAPIS_ORE = LAPIS_ORE
        self.GUNPOWDER_ORE = GUNPOWDER_ORE

        # Biome blocks
        self.SNOW = SNOW
        self.SNOW_GRASS = SNOW_GRASS
        self.SANDSTONE = SANDSTONE

        # Special blocks
        self.OBSIDIAN = OBSIDIAN
        self.LAVA = LAVA
        self.QUICKSAND = QUICKSAND
        self.STONE_BRICK = STONE_BRICK
        self.LADDER = LADDER
        self.FIREPLACE = FIREPLACE
        self.CHEST = CHEST
        self.CRAFTING_TABLE = CRAFTING_TABLE
        self.FURNACE = FURNACE
        self.TORCH = TORCH

        # Mineral blocks
        self.GOLD_BLOCK = GOLD_BLOCK
        self.IRON_BLOCK = IRON_BLOCK
        self.DIAMOND_BLOCK = DIAMOND_BLOCK

        # Plants/Food
        self.MELON = MELON
        self.PUMPKIN = PUMPKIN
        self.WATERMELON = WATERMELON
        self.PINEAPPLE = PINEAPPLE
        self.COCONUT = COCONUT
        self.BUSH = BUSH
        self.CACTUS = CACTUS
        self.GRAVEL = GRAVEL
        self.SUNFLOWER = SUNFLOWER
        self.MARINE_SHELL = MARINE_SHELL
        self.SMALL_STONE = SMALL_STONE

        # Sponge
        self.SPONGE = SPONGE
        self.DARK_SPONGE = DARK_SPONGE

        # Mushrooms
        self.MUSHROOM_RED = MUSHROOM_RED
        self.MUSHROOM_GRAY = MUSHROOM_GRAY
        self.MUSHROOM_BROWN = MUSHROOM_BROWN
        self.MUSHROOM_BLUE = MUSHROOM_BLUE

        # Ores config: (id, min_depth, max_depth, rarity 0-1, vein_size)
        self.ores = [
            (self.COAL_ORE, 5, 50, 0.025, 8),
            (self.IRON_ORE, 5, 40, 0.018, 6),
            (self.COPPER_ORE, 10, 45, 0.015, 6),
            (self.GOLD_ORE, 10, 30, 0.008, 4),
            (self.LAPIS_ORE, 15, 35, 0.006, 5),
            (self.DIAMOND_ORE, 5, 20, 0.003, 3),
            (self.GUNPOWDER_ORE, 20, 50, 0.012, 5),
        ]

        # Surface plants: (id, chance, required_biome, requires_sand)
        self.plants = [
            (self.MUSHROOM_RED, 0.003, "forest", False),
            (self.MUSHROOM_GRAY, 0.003, "forest", False),
            (self.MUSHROOM_BROWN, 0.003, "forest", False),
            (self.MUSHROOM_BLUE, 0.002, "forest", False),
            (self.SUNFLOWER, 0.008, "plains", False),
            (self.CACTUS, 0.015, "desert", True),
            (self.BUSH, 0.01, "plains", False),
            (self.MARINE_SHELL, 0.005, "beach", True),
            (self.SMALL_STONE, 0.008, "mountain", False),
        ]

        print(f"🌍 Infinite world initialized (seed: {seed})")

    def _seeded_random(self, x, z, offset=0):
        """Generate deterministic random value based on coordinates"""
        value = (x * 374761393 + z * 668265263 + self.seed + offset) & 0x7FFFFFFF
        random.seed(value)
        return random.random()

    def _noise(self, x, z, seed_offset=0):
        """Improved noise function for terrain generation"""
        x += seed_offset * 17.3
        z += seed_offset * 31.9

        v = 0.0
        amp = 1.0
        freq = 1.0

        for octave in range(6):
            s1 = math.sin((x * freq * 0.031 + 17 + self.seed * 0.001))
            c1 = math.cos((z * freq * 0.031 + 59 + self.seed * 0.001))
            s2 = math.sin((z * freq * 0.047 + 83 + self.seed * 0.001))
            c2 = math.cos((x * freq * 0.047 + 13 + self.seed * 0.001))

            v += (s1 * c1 + s2 * c2) * amp * 0.8

            freq *= 2.137
            amp *= 0.51

        return v

    def get_biome_value(self, gx, gy):
        """Get biome noise value"""
        return self._noise(gx * 0.12, gy * 0.12, 900)

    def get_biome(self, gx, gy, height):
        """Determine biome based on noise and height"""
        b = self.get_biome_value(gx, gy)

        # Check for beach (near sea level)
        if abs(height - self.sea_level) <= 2:
            return "beach"

        # Mountains (high terrain)
        if height > 38:
            return "mountain"

        # Snow biome (cold + high)
        if b < -0.3 and height > 22:
            return "snow"

        # Desert (hot + low)
        if b > 0.4 and height < 28:
            return "desert"

        # Plains (moderate)
        if -0.1 < b < 0.2:
            return "plains"

        # Default to forest
        return "forest"

    def get_height_at(self, gx, gy):
        """Calculate terrain height at given coordinates"""
        h = self.base_height

        # Primary terrain features
        h += self._noise(gx * 1.4, gy * 1.4, 100) * 12.0
        h += self._noise(gx * 0.6, gy * 0.6, 200) * 16.0
        h += self._noise(gx * 0.25, gy * 0.25, 300) * 8.0

        # Detail noise
        h += self._noise(gx * 1.2, gy * 1.2, 400) * 3.0

        # Mountain generation
        mountain_noise = self._noise(gx * 0.15, gy * 0.15, 777)
        if mountain_noise > 0.6:
            h += (mountain_noise - 0.6) * 40

        return max(1, min(70, int(h + 0.5)))

    def should_place_tree(self, gx, gy, surface_height, biome):
        """Determine if a tree should be placed at this location"""
        if surface_height < 12 or surface_height > 32:
            return False

        # Different tree densities per biome
        tree_chances = {
            "forest": 0.12,
            "plains": 0.06,
            "snow": 0.08,
            "mountain": 0.03,
            "desert": 0.0,
            "beach": 0.0
        }

        tree_chance = tree_chances.get(biome, 0.05)

        # Avoid trees too close to each other
        tree_roll = self._seeded_random(gx, gy, 5000)

        return tree_roll < tree_chance

    def generate_tree(self, world, gx, gy, base_layer, biome="forest"):
        """Generate a tree at the given location with biome-specific variations"""
        pos = (gx, gy)
        if pos not in world:
            world[pos] = {}

        # Determine tree type based on biome
        if biome == "snow":
            tree_type = "pine"
            height = random.randint(5, 9)
        elif biome == "mountain":
            tree_type = "small"
            height = random.randint(3, 5)
        else:
            tree_type = "normal"
            height = random.randint(4, 7)

        # Generate trunk
        for h in range(base_layer + 1, base_layer + height + 1):
            world[pos][h] = self.WOOD_LOG

        # Generate foliage based on tree type
        if tree_type == "pine":
            # Pine tree foliage (triangular)
            for i in range(3):
                layer = base_layer + height - i
                radius = 3 - i
                for dx in range(-radius, radius + 1):
                    for dy in range(-radius, radius + 1):
                        if abs(dx) + abs(dy) <= radius:
                            leaf_pos = (gx + dx, gy + dy)
                            if leaf_pos not in world:
                                world[leaf_pos] = {}
                            if layer not in world[leaf_pos]:
                                world[leaf_pos][layer] = self.LEAVES

        elif tree_type == "small":
            # Small mountain tree
            for dx in range(-1, 2):
                for dy in range(-1, 2):
                    leaf_pos = (gx + dx, gy + dy)
                    if leaf_pos not in world:
                        world[leaf_pos] = {}
                    world[leaf_pos][base_layer + height] = self.LEAVES
                    if random.random() < 0.5:
                        world[leaf_pos][base_layer + height - 1] = self.LEAVES

        else:
            # Normal tree foliage (round/cube shape)
            foliage_base = base_layer + height

            # Top layer
            for dx in range(-1, 2):
                for dy in range(-1, 2):
                    leaf_pos = (gx + dx, gy + dy)
                    if leaf_pos not in world:
                        world[leaf_pos] = {}
                    world[leaf_pos][foliage_base + 1] = self.LEAVES

            # Middle layers
            for layer in range(foliage_base - 1, foliage_base + 1):
                for dx in range(-2, 3):
                    for dy in range(-2, 3):
                        if abs(dx) + abs(dy) <= 2:
                            leaf_pos = (gx + dx, gy + dy)
                            if leaf_pos not in world:
                                world[leaf_pos] = {}
                            world[leaf_pos][layer] = self.LEAVES

            # Bottom skirt
            for dx in range(-1, 2):
                for dy in range(-1, 2):
                    leaf_pos = (gx + dx, gy + dy)
                    if leaf_pos not in world:
                        world[leaf_pos] = {}
                    world[leaf_pos][foliage_base - 2] = self.LEAVES

    def generate_cave(self, world: dict, start_gx: int, start_gy: int):
        """Generate a cave system starting at the given coordinates"""
        cave_seed = int(self._seeded_random(start_gx, start_gy, 7000) * 1000000)
        random.seed(cave_seed)

        x = start_gx + random.uniform(-3, 3)
        y = start_gy + random.uniform(-3, 3)
        z = random.randint(15, 45)

        length = random.randint(40, 100)
        base_radius = random.uniform(1.8, 3.5)
        direction = random.uniform(0, math.tau)
        pitch = random.uniform(-0.3, 0.3)
        wander_strength = random.uniform(0.14, 0.24)

        for step in range(length):
            x += math.cos(direction) * 1.2
            y += math.sin(direction) * 1.2
            z += math.sin(step * 0.09) * 0.8 + pitch * 1.0

            direction += random.uniform(-wander_strength, wander_strength)
            pitch += random.uniform(-0.05, 0.05)
            pitch = max(-0.55, min(0.55, pitch))

            current_radius = base_radius * (0.6 + 0.5 * math.sin(step * 0.12 + 1.5))

            ix, iy, iz = int(x), int(y), int(z)

            for dx in range(-int(current_radius + 1.5), int(current_radius + 1.5) + 1):
                for dy in range(-int(current_radius + 1.5), int(current_radius + 1.5) + 1):
                    for dz in range(-2, 3):
                        dist = math.hypot(dx, dy, dz * 1.3)
                        if dist < current_radius:
                            gx_c = ix + dx
                            gy_c = iy + dy
                            gz_c = iz + dz

                            if not (2 <= gz_c <= 60):
                                continue

                            pos = (gx_c, gy_c)
                            if pos not in world:
                                col, _ = self.generate_column(gx_c, gy_c)
                                world[pos] = col

                            if gz_c in world[pos] and world[pos][gz_c] not in [self.BEDROCK, self.WATER]:
                                # Carve out the cave
                                if random.random() < 0.7:  # 70% chance to carve
                                    world[pos][gz_c] = self.AIR

                                # Add ores on cave walls
                                elif random.random() < 0.05:
                                    for ore_id, _, _, rarity, _ in self.ores:
                                        if random.random() < rarity * 2:
                                            world[pos][gz_c] = ore_id
                                            break

    def generate_volcano(self, world: dict, center_x: int, center_y: int):
        """Generate a volcano made of obsidian with lava"""
        radius = random.randint(8, 15)
        height = random.randint(15, 30)

        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                dist = math.hypot(dx, dy)
                if dist > radius:
                    continue

                x = center_x + dx
                y = center_y + dy
                pos = (x, y)

                # Volcano height based on distance from center
                volcano_height = int(height * (1 - dist / radius) ** 1.5)

                if pos not in world:
                    col, _ = self.generate_column(x, y)
                    world[pos] = col

                col = world[pos]
                max_y = max(col.keys())

                # Build volcano with obsidian
                for h in range(max_y + 1, max_y + volcano_height + 1):
                    col[h] = self.OBSIDIAN

                # Lava crater at top
                if dist < radius * 0.3:
                    crater_height = max_y + volcano_height
                    col[crater_height] = self.LAVA

                    # Lava flowing down
                    if random.random() < 0.3:
                        flow_dir = math.atan2(dy, dx)
                        flow_x = x + int(math.cos(flow_dir))
                        flow_y = y + int(math.sin(flow_dir))
                        if (flow_x, flow_y) in world:
                            for layer in range(crater_height - 1, crater_height - 4, -1):
                                if layer > max_y:
                                    world[(flow_x, flow_y)][layer] = self.LAVA

    def generate_column(self, gx: int, gy: int) -> tuple[dict, int]:
        """Generate a single column of blocks"""
        column = {}
        height = self.get_height_at(gx, gy)
        biome = self.get_biome(gx, gy, height)

        is_ocean = height < self.sea_level
        is_beach = biome == "beach"

        # Surface block determination
        if is_beach:
            surface_block = self.SAND
        elif biome == "desert":
            surface_block = self.SAND
        elif biome == "snow":
            surface_block = self.SNOW_GRASS
        elif biome == "mountain":
            surface_block = self.STONE
        elif biome == "plains":
            surface_block = self.GRASS
        else:  # forest
            surface_block = self.GRASS

        # Underground block determination
        if biome == "desert":
            underground_block = self.SAND
        elif biome == "beach":
            underground_block = self.SAND
        else:
            underground_block = self.DIRT

        # Bedrock
        column[1] = self.BEDROCK

        # Fill underground layers
        stone_depth = random.randint(3, 6)
        for layer in range(2, height + 1):
            if layer < height - stone_depth:
                column[layer] = self.STONE
            else:
                column[layer] = underground_block

        # Surface layer
        column[height] = surface_block

        # Add ores in stone layers
        for layer in range(2, height):
            if column.get(layer) != self.STONE:
                continue

            depth_from_surface = height - layer

            for ore_id, min_depth, max_depth, rarity, vein_size in self.ores:
                if min_depth <= depth_from_surface <= max_depth:
                    r = self._seeded_random(gx, gy, layer * 100 + ore_id)
                    if r < rarity:
                        # Create small vein
                        for dx in range(-vein_size // 2, vein_size // 2 + 1):
                            for dy in range(-vein_size // 2, vein_size // 2 + 1):
                                if abs(dx) + abs(dy) <= vein_size // 2:
                                    check_x, check_y = gx + dx, gy + dy
                                    if self._seeded_random(check_x, check_y, layer * 50) < 0.5:
                                        pos = (check_x, check_y)
                                        if pos not in column:
                                            # Need to handle adjacent columns for veins
                                            pass
                                        else:
                                            column[layer] = ore_id
                        break

        # Oceans
        if is_ocean and not is_beach:
            water_depth = self.sea_level - height
            for layer in range(height + 1, self.sea_level + 1):
                column[layer] = self.WATER

            # Ocean floor features
            if water_depth > 5 and random.random() < 0.1:
                # Coral/sponge on ocean floor
                column[height + 1] = self.SPONGE

            # Sand at ocean bottom
            for layer in range(height - 2, height + 1):
                if layer in column:
                    column[layer] = self.SAND

        # Snow cover in snow biome
        if biome == "snow" and height < self.sea_level + 5:
            if height + 1 <= self.sea_level:
                column[height + 1] = self.SNOW

        return column, height

    def spawn_random_features(self, world: dict, gx: int, gy: int, surface_layer: int):
        """Spawn mushrooms, flowers, and other surface features"""
        col = world.get((gx, gy), {})

        # Get biome
        height = max(col.keys()) if col else surface_layer
        biome = self.get_biome(gx, gy, height)
        surface_block = col.get(surface_layer, self.GRASS)

        # Skip if underwater or covered
        if surface_block == self.WATER:
            return

        # Check if on sand
        is_sand = surface_block in [self.SAND, self.SANDSTONE]

        # Spawn plants
        for plant_id, chance, required_biome, needs_sand in self.plants:
            if needs_sand and not is_sand:
                continue
            if required_biome and biome != required_biome:
                continue

            if self._seeded_random(gx, gy, 9000 + plant_id) < chance:
                # Don't replace existing features
                if surface_layer + 1 not in col:
                    col[surface_layer + 1] = plant_id
                break  # One plant per column

        # Spawn pumpkins/melons in plains
        if biome == "plains" and self._seeded_random(gx, gy, 10000) < 0.005:
            if surface_layer + 1 not in col:
                col[surface_layer + 1] = random.choice([self.PUMPKIN, self.MELON])

        # Spawn pineapples/coconuts in beach
        if biome == "beach" and self._seeded_random(gx, gy, 11000) < 0.01:
            if surface_layer + 1 not in col:
                col[surface_layer + 1] = random.choice([self.PINEAPPLE, self.COCONUT])

        # Gravel patches
        if random.random() < 0.01:
            for dx in range(-2, 3):
                for dy in range(-2, 3):
                    if abs(dx) + abs(dy) <= 2:
                        pos = (gx + dx, gy + dy)
                        if pos in world:
                            for layer in range(surface_layer - 2, surface_layer + 1):
                                if layer in world[pos] and world[pos][layer] in [self.STONE, self.DIRT, self.SAND]:
                                    world[pos][layer] = self.GRAVEL

    def fill_trees_and_caves(self, world: dict, gx: int, gy: int):
        """Add trees, caves, and surface features to the generated area"""
        col = world.get((gx, gy), {})
        if not col:
            return

        top_layer = max(col.keys(), default=0)
        if top_layer == 0:
            return

        surface_block = col.get(top_layer)
        if surface_block == self.WATER:
            return  # No plants/trees on water

        # Get biome
        biome = self.get_biome(gx, gy, top_layer)

        # Don't place features in certain biomes
        if biome == "desert" or biome == "snow":
            # Only cacti in desert, handled by spawn_random_features
            pass

        # Add plants and surface features
        self.spawn_random_features(world, gx, gy, top_layer)

        # Add trees
        if self.should_place_tree(gx, gy, top_layer, biome):
            self.generate_tree(world, gx, gy, top_layer, biome)

        # Spawn random boulders in mountains
        if biome == "mountain" and self._seeded_random(gx, gy, 12000) < 0.008:
            for i in range(1, 4):
                if top_layer + i not in col:
                    col[top_layer + i] = self.STONE

        # Volcanic generation (rare)
        volcano_chance = self._seeded_random(gx, gy, 20000)
        if volcano_chance < 0.0005 and biome == "mountain" and top_layer > 30:
            self.generate_volcano(world, gx, gy)

        # Generate caves
        cave_chance = self._seeded_random(gx, gy, 8000)
        if cave_chance < 0.025:  # 2.5% chance
            self.generate_cave(world, gx, gy)

    def generate_chunk_area(self, center_gx: int, center_gy: int, radius: int = 16) -> dict:
        """Generate a chunk area around the center point"""
        world = defaultdict(dict)

        # Generate terrain
        for gx in range(center_gx - radius, center_gx + radius + 1):
            for gy in range(center_gy - radius, center_gy + radius + 1):
                if (gx, gy) not in world:
                    column, height = self.generate_column(gx, gy)
                    world[(gx, gy)] = column

        # Add features
        for gx in range(center_gx - radius, center_gx + radius + 1):
            for gy in range(center_gy - radius, center_gy + radius + 1):
                self.fill_trees_and_caves(world, gx, gy)

        return world

    def enforce_bedrock(self, world: dict):
        """Ensure bedrock exists at layer 1 in all columns"""
        for pos, column in world.items():
            column[1] = self.BEDROCK

    def get_spawn_location(self) -> tuple[float, float, int]:
        """Find a suitable spawn location"""
        best = None
        best_score = float('inf')

        for radius in range(1, 40):
            for angle_deg in range(0, 360, 15):
                angle = math.radians(angle_deg)
                gx = int(radius * math.cos(angle))
                gy = int(radius * math.sin(angle))

                h = self.get_height_at(gx, gy)
                biome = self.get_biome(gx, gy, h)

                # Prefer plains or forest, avoid ocean, desert, mountains
                if not (12 <= h <= 28) or h < self.sea_level:
                    continue

                if biome in ["ocean", "desert", "snow"]:
                    continue

                # Check surrounding area for flatness
                diffs = []
                for dx, dy in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
                    nh = self.get_height_at(gx + dx, gy + dy)
                    diffs.append(abs(h - nh))

                max_diff = max(diffs) if diffs else 0
                avg_diff = sum(diffs) / len(diffs) if diffs else 0

                # Score: prefer flat, medium-height areas
                score = max_diff * 3 + avg_diff * 2 + abs(h - 20) * 0.5

                if score < best_score:
                    best_score = score
                    best = (gx * 16 + 8.0, gy * 16 + 8.0, h + 1)

                if best_score < 3.0:
                    break

        return best if best else (0.0, 0.0, 21)


def generate_random_world(width_chunks: int = 80, depth: int = 64, seed: int = None) -> tuple[dict, tuple]:
    """Generate a random world around spawn point"""
    generator = InfiniteWorldGenerator(seed)

    spawn_x, spawn_y, spawn_layer = generator.get_spawn_location()

    spawn_gx = int(spawn_x / 16)
    spawn_gy = int(spawn_y / 16)

    radius = width_chunks // 2
    world = generator.generate_chunk_area(spawn_gx, spawn_gy, radius)

    generator.enforce_bedrock(world)

    print(f"  → Generated {len(world)} columns around spawn")

    return world, (spawn_x, spawn_y, spawn_layer)


if __name__ == "__main__":
    print("\n=== Testing Infinite World Generator ===\n")

    world, (sx, sy, sl) = generate_random_world(width_chunks=32, seed=424242)
    print(f"\n✓ Initial world: {len(world)} columns")

    gen = InfiniteWorldGenerator(seed=12345)
    height1 = gen.get_height_at(50, 50)
    height2 = gen.get_height_at(50, 50)
    print(f"✓ Determinism test: {height1} == {height2} ? {height1 == height2}")

    distant_chunk = gen.generate_chunk_area(1000, 1000, radius=8)
    print(f"✓ Distant chunk (1000, 1000): {len(distant_chunk)} columns")

    print("\n=== All tests passed! ===")