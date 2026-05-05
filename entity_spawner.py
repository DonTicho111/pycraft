# entity_spawner.py
import random
import math

# entity_spawner.py
import random
import math


class EntitySpawner:
    """Handles spawning entities in the world"""

    def __init__(self, entity_manager):
        self.entity_manager = entity_manager
        self.spawn_timer = 0
        self.spawn_interval = 5.0  # Seconds between spawn attempts
        self.last_spawn_position = (0, 0)

    def update(self, dt, player_x, player_y, player_layer, layers, trees_positions):
        """Update spawn timers and spawn entities - called every frame"""
        self.spawn_timer += dt

        # Check if player has moved enough to trigger new spawns
        dx = player_x - self.last_spawn_position[0]
        dy = player_y - self.last_spawn_position[1]
        distance_moved = math.sqrt(dx * dx + dy * dy)

        # Spawn when timer expires OR player has moved far enough
        if self.spawn_timer >= self.spawn_interval or distance_moved > 100:
            self.spawn_timer = 0
            self.last_spawn_position = (player_x, player_y)
            self.try_spawn_entities(player_x, player_y, player_layer, layers, trees_positions)

    def try_spawn_entities(self, player_x, player_y, player_layer, layers, trees_positions):
        """Attempt to spawn various entities around the player"""

        # Don't spawn too close to player
        min_spawn_distance = 150
        max_spawn_distance = 400

        # Random chance to spawn different entity types
        spawn_type = random.random()

        # Spawn animals (40% chance)
        if spawn_type < 0.4:
            self.spawn_animal(player_x, player_y, player_layer, layers, min_spawn_distance, max_spawn_distance)

        # Spawn items (30% chance)
        elif spawn_type < 0.7:
            self.spawn_item(player_x, player_y, player_layer, layers, min_spawn_distance, max_spawn_distance)

        # Spawn eggs in trees (20% chance)
        elif spawn_type < 0.9 and trees_positions:
            self.spawn_eggs_in_trees(player_x, player_y, player_layer, trees_positions, min_spawn_distance)

        # Spawn creatures (10% chance)
        else:
            self.spawn_creature(player_x, player_y, player_layer, layers, min_spawn_distance + 50,
                                max_spawn_distance + 100)

    def spawn_animal(self, player_x, player_y, player_layer, layers, min_dist, max_dist):
        """Spawn an animal entity"""
        angle = random.uniform(0, 2 * math.pi)
        distance = random.uniform(min_dist, max_dist)

        x = player_x + math.cos(angle) * distance
        y = player_y + math.sin(angle) * distance
        gx = int(x // 16)
        gy = int(y // 16)

        # Get ground layer
        col = layers.get((gx, gy), {})
        if not col:
            return

        ground_layer = max(col.keys())
        spawn_layer = ground_layer + 1

        # Animal types
        animals = [
            'chicken', 'cow', 'pig', 'sheep', 'horse',
            'dog', 'cat', 'turtle', 'lizard', 'snake',
            'fish', 'bee'
        ]

        # Choose animal based on biome
        surface_block = col.get(ground_layer, 0)
        if surface_block == 7:  # Sand - desert animals
            animals = ['lizard', 'snake', 'scorpion']
        elif surface_block == 9:  # Water - aquatic animals
            animals = ['fish', 'octopus', 'turtle']

        animal = random.choice(animals)
        self.entity_manager.spawn_animal(x, y, spawn_layer, animal)

    def spawn_item(self, player_x, player_y, player_layer, layers, min_dist, max_dist):
        """Spawn an item entity"""
        angle = random.uniform(0, 2 * math.pi)
        distance = random.uniform(min_dist, max_dist)

        x = player_x + math.cos(angle) * distance
        y = player_y + math.sin(angle) * distance
        gx = int(x // 16)
        gy = int(y // 16)

        # Get ground layer
        col = layers.get((gx, gy), {})
        if not col:
            return

        ground_layer = max(col.keys())
        spawn_layer = ground_layer + 1

        # Item types
        items = [
            'stick', 'stone', 'rock', 'egg', 'corn_cob',
            'tomato', 'mushroom', 'gold_nugget', 'mollusk_shell'
        ]

        item = random.choice(items)
        self.entity_manager.spawn_item(x, y, spawn_layer, item)

    def spawn_eggs_in_trees(self, player_x, player_y, player_layer, trees_positions, min_dist):
        """Spawn eggs in nearby trees"""
        for tree_pos in trees_positions[:5]:  # Check up to 5 trees
            tree_x, tree_y, tree_layer = tree_pos

            # Check if tree is within range
            dx = tree_x - player_x
            dy = tree_y - player_y
            dist = math.sqrt(dx * dx + dy * dy)

            if min_dist < dist < 500:
                # Random chance to spawn eggs in this tree
                if random.random() < 0.3:
                    num_eggs = random.randint(1, 3)
                    for i in range(num_eggs):
                        # Spawn eggs around the tree
                        angle = random.uniform(0, 2 * math.pi)
                        offset_dist = random.uniform(10, 30)
                        egg_x = tree_x + math.cos(angle) * offset_dist
                        egg_y = tree_y + math.sin(angle) * offset_dist
                        egg_layer = tree_layer + random.randint(0, 2)

                        self.entity_manager.spawn_item(egg_x, egg_y, egg_layer, 'egg')

    def spawn_creature(self, player_x, player_y, player_layer, layers, min_dist, max_dist):
        """Spawn a hostile creature"""
        angle = random.uniform(0, 2 * math.pi)
        distance = random.uniform(min_dist, max_dist)

        x = player_x + math.cos(angle) * distance
        y = player_y + math.sin(angle) * distance
        gx = int(x // 16)
        gy = int(y // 16)

        # Get ground layer
        col = layers.get((gx, gy), {})
        if not col:
            return

        ground_layer = max(col.keys())
        spawn_layer = ground_layer + 1

        # Creature types
        creatures = ['giant_scorpion', 'spider', 'snake']

        # Choose based on biome
        surface_block = col.get(ground_layer, 0)
        if surface_block == 7:  # Desert
            creatures = ['giant_scorpion', 'snake']
        elif surface_block == 2:  # Grass/forest
            creatures = ['spider', 'snake']

        creature = random.choice(creatures)
        self.entity_manager.spawn_creature(x, y, spawn_layer, creature)

    def force_spawn_near_player(self, player_x, player_y, player_layer, layers, entity_type, entity_name):
        """Force spawn an entity near the player (debug/event use)"""
        angle = random.uniform(0, 2 * math.pi)
        distance = random.uniform(30, 80)

        x = player_x + math.cos(angle) * distance
        y = player_y + math.sin(angle) * distance
        gx = int(x // 16)
        gy = int(y // 16)

        col = layers.get((gx, gy), {})
        if not col:
            ground_layer = player_layer - 1
        else:
            ground_layer = max(col.keys())

        spawn_layer = ground_layer + 1

        if entity_type == 'animal':
            self.entity_manager.spawn_animal(x, y, spawn_layer, entity_name)
        elif entity_type == 'item':
            self.entity_manager.spawn_item(x, y, spawn_layer, entity_name)
        elif entity_type == 'creature':
            self.entity_manager.spawn_creature(x, y, spawn_layer, entity_name)
        elif entity_type == 'human':
            self.entity_manager.spawn_human(x, y, spawn_layer, entity_name)

    def get_spawn_stats(self):
        """Get spawn statistics"""
        return {
            'spawn_timer': self.spawn_timer,
            'spawn_interval': self.spawn_interval,
            'last_spawn_position': self.last_spawn_position
        }