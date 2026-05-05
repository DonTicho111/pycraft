# entity_system.py - COMPLETE FIXED VERSION
import pygame
import math
import random
from sprites import SpriteManager


# ========== PROJECTILE CLASS ==========
class PoopProjectile:
    def __init__(self, start_screen_x, start_screen_y, target_screen_x, target_screen_y,
                 speed=500, max_distance=600):
        self.screen_x = float(start_screen_x)
        self.screen_y = float(start_screen_y)
        self.z = 0

        dx = target_screen_x - start_screen_x
        dy = target_screen_y - start_screen_y
        length = math.sqrt(dx * dx + dy * dy)

        if length > 0:
            self.vx = (dx / length) * speed
            self.vy = (dy / length) * speed
        else:
            self.vx = self.vy = 0

        self.start_x = start_screen_x
        self.start_y = start_screen_y
        self.target_x = target_screen_x
        self.target_y = target_screen_y
        self.speed = speed
        self.max_distance = max_distance
        self.distance_traveled = 0.0
        self.radius = 8
        self.color = (139, 69, 19)
        self.trail_color = (101, 67, 33)
        self.life = 5.0
        self.active = True
        self.trail_positions = []
        self.max_trail_length = 10

    def update(self, dt):
        if not self.active:
            return False

        self.screen_x += self.vx * dt
        self.screen_y += self.vy * dt

        dx = self.screen_x - self.start_x
        dy = self.screen_y - self.start_y
        self.distance_traveled = math.sqrt(dx * dx + dy * dy)

        if self.distance_traveled > 0:
            self.trail_positions.append((self.screen_x, self.screen_y))
            if len(self.trail_positions) > self.max_trail_length:
                self.trail_positions.pop(0)

        if self.distance_traveled >= self.max_distance:
            self.active = False
            return False

        self.life -= dt
        if self.life <= 0:
            self.active = False
            return False

        if (self.screen_x < -100 or self.screen_x > 900 or
                self.screen_y < -100 or self.screen_y > 900):
            self.active = False
            return False

        return True

    def draw(self, screen):
        if not self.active:
            return

        x = int(self.screen_x)
        y = int(self.screen_y)

        # Draw trail
        for i, (trail_x, trail_y) in enumerate(reversed(self.trail_positions)):
            t = i / max(1, len(self.trail_positions))
            trail_radius = max(2, int(self.radius * (1 - t * 0.6)))
            pygame.draw.circle(screen, self.trail_color, (int(trail_x), int(trail_y)), trail_radius)

        # Draw glow
        glow_radius = self.radius + 3
        glow_surf = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (255, 150, 50, 80), (glow_radius, glow_radius), glow_radius)
        screen.blit(glow_surf, (x - glow_radius, y - glow_radius))

        # Main body
        pygame.draw.circle(screen, self.color, (x, y), self.radius)
        pygame.draw.circle(screen, (101, 67, 33), (x, y), self.radius - 2)
        pygame.draw.circle(screen, (255, 200, 100), (x, y), self.radius - 1)
        pygame.draw.circle(screen, (255, 255, 200), (x, y), self.radius, 1)


# ========== WORLD ENTITY CLASSES ==========
# entity_system.py - Fixed entity drawing with proper camera rotation

class Entity:
    """Base class for all world entities"""

    def __init__(self, x, y, layer, sprite_name, info):
        self.x = x
        self.y = y
        self.layer = layer
        self.sprite_name = sprite_name
        self.info = info
        self.active = True
        self.radius = 8

    def update(self, dt, player_x, player_y, player_layer):
        pass

    def draw(self, screen, sprite_manager, world_to_screen_func, camera_angle, zoom, current_visual_layer):
        """Draw entity with proper camera-relative positioning and rotation"""
        # Calculate screen position using the same world_to_screen function as blocks
        # This ensures entities stay fixed to world coordinates
        screen_x, screen_y = world_to_screen_func(self.x, self.y, self.layer)

        # Get base sprite (16x16)
        base_sprite = sprite_manager.get_sprite(self.sprite_name)

        if base_sprite:
            # Base size is always 16x16
            base_size = 16

            # Scale based on zoom but keep pixelated
            scale = max(1.0, zoom * 0.75)
            sprite_size = max(16, int(base_size * scale))

            # Scale using nearest neighbor (preserves pixel art)
            scaled = pygame.transform.scale(base_sprite, (sprite_size, sprite_size))

            # IMPORTANT: Don't rotate the entity sprite itself!
            # The world_to_screen function already handles camera rotation positioning
            # Sprites should always face "up" (toward camera) in top-down view
            # No rotation needed - they stay upright relative to screen

            # Draw shadow first (small circle under entity)
            shadow_size = max(6, int(8 * zoom * 0.3))
            shadow_surf = pygame.Surface((shadow_size * 2, shadow_size * 2), pygame.SRCALPHA)
            pygame.draw.circle(shadow_surf, (0, 0, 0, 100), (shadow_size, shadow_size), shadow_size)
            screen.blit(shadow_surf, (screen_x - shadow_size, screen_y + sprite_size // 3))

            # Draw the sprite (no rotation, always facing camera)
            draw_x = screen_x - scaled.get_width() // 2
            draw_y = screen_y - scaled.get_height() // 2
            screen.blit(scaled, (draw_x, draw_y))

        return (screen_x, screen_y)


class ItemEntity(Entity):
    def __init__(self, x, y, layer, item_type):
        info = {'type': item_type, 'pickup_radius': 12}
        super().__init__(x, y, layer, item_type, info)

        # Add floating/bobbing animation
        self.bob_offset = 0
        self.bob_speed = random.uniform(2, 4)

    def update(self, dt, player_x, player_y, player_layer):
        # Bobbing animation
        self.bob_offset += dt * self.bob_speed

        dx = self.x - player_x
        dy = self.y - player_y
        dz = self.layer - player_layer
        distance = math.sqrt(dx * dx + dy * dy + dz * dz)
        if distance < self.info['pickup_radius']:
            self.active = False
            return self.info['type']
        return None

    def draw(self, screen, sprite_manager, world_to_screen_func, camera_angle, zoom, current_visual_layer):
        """Draw item with bobbing animation, no rotation"""
        # Calculate screen position
        screen_x, screen_y = world_to_screen_func(self.x, self.y, self.layer)

        # Add bobbing effect (move up and down)
        bob_y = math.sin(self.bob_offset) * 4

        base_sprite = sprite_manager.get_sprite(self.sprite_name)

        if base_sprite:
            scale = max(1.0, zoom * 0.75)
            sprite_size = max(16, int(16 * scale))
            scaled = pygame.transform.scale(base_sprite, (sprite_size, sprite_size))

            # Items don't rotate, just float
            draw_x = screen_x - scaled.get_width() // 2
            draw_y = screen_y - scaled.get_height() // 2 + bob_y

            # Draw glow effect for items
            glow_surf = pygame.Surface((sprite_size + 8, sprite_size + 8), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (255, 255, 100, 50), (sprite_size // 2 + 4, sprite_size // 2 + 4),
                               sprite_size // 2 + 4)
            screen.blit(glow_surf, (draw_x - 4, draw_y - 4))

            screen.blit(scaled, (draw_x, draw_y))

        return (screen_x, screen_y)

class AnimalEntity(Entity):
    def __init__(self, x, y, layer, animal_type):
        info = {
            'type': animal_type,
            'speed': random.uniform(20, 50),
            'move_timer': 0,
            'direction_x': random.uniform(-1, 1),
            'direction_y': random.uniform(-1, 1),
            'wander_radius': 50,
            'facing_angle': 0  # Add facing direction
        }
        super().__init__(x, y, layer, animal_type, info)
        self.start_x = x
        self.start_y = y

    def update(self, dt, player_x, player_y, player_layer):
        self.info['move_timer'] += dt
        if self.info['move_timer'] > random.uniform(1, 3):
            self.info['direction_x'] = random.uniform(-1, 1)
            self.info['direction_y'] = random.uniform(-1, 1)
            self.info['move_timer'] = 0

        # Store previous position to calculate facing angle
        old_x, old_y = self.x, self.y

        self.x += self.info['direction_x'] * self.info['speed'] * dt
        self.y += self.info['direction_y'] * self.info['speed'] * dt

        # Calculate facing angle based on movement direction
        dx = self.x - old_x
        dy = self.y - old_y
        if dx != 0 or dy != 0:
            self.info['facing_angle'] = math.degrees(math.atan2(dy, dx))

        dx = self.x - self.start_x
        dy = self.y - self.start_y
        distance = math.sqrt(dx * dx + dy * dy)
        if distance > self.info['wander_radius']:
            self.info['direction_x'] = -self.info['direction_x'] * 0.5
            self.info['direction_y'] = -self.info['direction_y'] * 0.5
        return None

    def draw(self, screen, sprite_manager, world_to_screen_func, camera_angle, zoom, current_visual_layer):
        """Draw animal with movement-facing rotation, NOT camera rotation"""
        # Calculate screen position (camera handles world position)
        screen_x, screen_y = world_to_screen_func(self.x, self.y, self.layer)

        # Get base sprite
        base_sprite = sprite_manager.get_sprite(self.sprite_name)

        if base_sprite:
            # Scale sprite
            scale = max(1.0, zoom * 0.75)
            sprite_size = max(16, int(16 * scale))
            scaled = pygame.transform.scale(base_sprite, (sprite_size, sprite_size))

            # Rotate sprite to face movement direction (relative to world)
            # This sprite rotates independently of camera
            rotated = pygame.transform.rotate(scaled, -self.info['facing_angle'])

            # Draw shadow
            shadow_size = max(6, int(8 * zoom * 0.3))
            shadow_surf = pygame.Surface((shadow_size * 2, shadow_size * 2), pygame.SRCALPHA)
            pygame.draw.circle(shadow_surf, (0, 0, 0, 100), (shadow_size, shadow_size), shadow_size)
            screen.blit(shadow_surf, (screen_x - shadow_size, screen_y + sprite_size // 3))

            # Draw rotated sprite
            draw_x = screen_x - rotated.get_width() // 2
            draw_y = screen_y - rotated.get_height() // 2
            screen.blit(rotated, (draw_x, draw_y))

        return (screen_x, screen_y)


class CreatureEntity(Entity):
    def __init__(self, x, y, layer, creature_type):
        info = {
            'type': creature_type,
            'speed': random.uniform(30, 80),
            'aggro_range': 100,
            'attack_range': 20,
            'health': 50,
            'facing_angle': 0
        }
        super().__init__(x, y, layer, creature_type, info)

    def update(self, dt, player_x, player_y, player_layer):
        dx = player_x - self.x
        dy = player_y - self.y
        dz = player_layer - self.layer
        distance = math.sqrt(dx * dx + dy * dy + dz * dz)

        if distance < self.info['aggro_range'] and abs(dz) < 3:
            # Face the player
            self.info['facing_angle'] = math.degrees(math.atan2(dy, dx))

            # Move toward player
            length = math.sqrt(dx * dx + dy * dy)
            if length > 0:
                self.x += (dx / length) * self.info['speed'] * dt
                self.y += (dy / length) * self.info['speed'] * dt
            if distance < self.info['attack_range']:
                return 'attack'
        return None

    def draw(self, screen, sprite_manager, world_to_screen_func, camera_angle, zoom, current_visual_layer):
        """Draw creature facing the player (movement direction)"""
        screen_x, screen_y = world_to_screen_func(self.x, self.y, self.layer)

        base_sprite = sprite_manager.get_sprite(self.sprite_name)

        if base_sprite:
            scale = max(1.0, zoom * 0.75)
            sprite_size = max(16, int(16 * scale))
            scaled = pygame.transform.scale(base_sprite, (sprite_size, sprite_size))

            # Rotate to face facing angle (toward player)
            rotated = pygame.transform.rotate(scaled, -self.info['facing_angle'])

            # Draw shadow
            shadow_size = max(6, int(8 * zoom * 0.3))
            shadow_surf = pygame.Surface((shadow_size * 2, shadow_size * 2), pygame.SRCALPHA)
            pygame.draw.circle(shadow_surf, (0, 0, 0, 100), (shadow_size, shadow_size), shadow_size)
            screen.blit(shadow_surf, (screen_x - shadow_size, screen_y + sprite_size // 3))

            draw_x = screen_x - rotated.get_width() // 2
            draw_y = screen_y - rotated.get_height() // 2
            screen.blit(rotated, (draw_x, draw_y))

        return (screen_x, screen_y)
class HumanEntity(Entity):
    def __init__(self, x, y, layer, human_type='human'):
        info = {
            'type': human_type,
            'speed': random.uniform(20, 40),
            'move_timer': 0,
            'direction_x': random.uniform(-1, 1),
            'direction_y': random.uniform(-1, 1),
            'dialogue': ["Hello!", "Nice day!", "Welcome!"]
        }
        super().__init__(x, y, layer, human_type, info)
        self.start_x = x
        self.start_y = y

    def update(self, dt, player_x, player_y, player_layer):
        self.info['move_timer'] += dt
        if self.info['move_timer'] > random.uniform(2, 4):
            self.info['direction_x'] = random.uniform(-1, 1)
            self.info['direction_y'] = random.uniform(-1, 1)
            self.info['move_timer'] = 0

        self.x += self.info['direction_x'] * self.info['speed'] * dt
        self.y += self.info['direction_y'] * self.info['speed'] * dt
        self.x = max(self.start_x - 100, min(self.start_x + 100, self.x))
        self.y = max(self.start_y - 100, min(self.start_y + 100, self.y))
        return None


# ========== MAIN ENTITY MANAGER ==========
class EntityManager:
    """Unified manager for projectiles AND world entities"""

    def __init__(self):
        # Projectiles (screen-based)
        self.projectiles = []
        self.max_projectiles = 50

        # World entities (world-based)
        self.world_entities = []
        self.sprite_manager = SpriteManager(16)  # 16x16 pixel art
        self.pickups_queue = []

        # Camera parameters
        self.current_zoom = 3.0
        self.current_visual_layer = 0

        self.player_radius = 5
        print("✅ EntityManager initialized with pixel art sprites")

    def set_camera_params(self, zoom, visual_layer):
        """Update camera parameters for proper sprite scaling"""
        self.current_zoom = zoom
        self.current_visual_layer = visual_layer

    # ========== PROJECTILE METHODS ==========
    def shoot_poop(self, target_screen_x, target_screen_y, start_layer=0, speed=500, max_distance=600):
        """Shoot projectile from screen center toward target"""
        screen_center_x = 400
        screen_center_y = 400

        if len(self.projectiles) >= self.max_projectiles:
            return None

        poop = PoopProjectile(
            screen_center_x, screen_center_y,
            target_screen_x, target_screen_y,
            speed, max_distance
        )
        self.projectiles.append(poop)
        return poop

    def update_projectiles(self, dt):
        """Update all projectiles"""
        active_projectiles = []
        for projectile in self.projectiles:
            if projectile.update(dt):
                active_projectiles.append(projectile)
        self.projectiles = active_projectiles
        return len(self.projectiles)

    def draw_projectiles(self, screen):
        """Draw all projectiles"""
        for projectile in self.projectiles:
            projectile.draw(screen)

    # ========== WORLD ENTITY METHODS ==========
    def spawn_item(self, x, y, layer, item_type):
        entity = ItemEntity(x, y, layer, item_type)
        self.world_entities.append(entity)
        return entity

    def spawn_animal(self, x, y, layer, animal_type):
        entity = AnimalEntity(x, y, layer, animal_type)
        self.world_entities.append(entity)
        return entity

    def spawn_creature(self, x, y, layer, creature_type):
        entity = CreatureEntity(x, y, layer, creature_type)
        self.world_entities.append(entity)
        return entity

    def spawn_human(self, x, y, layer, human_type='human'):
        entity = HumanEntity(x, y, layer, human_type)
        self.world_entities.append(entity)
        return entity

    def update_world_entities(self, dt, player_x, player_y, player_layer):
        """Update all world entities"""
        for entity in self.world_entities[:]:
            result = entity.update(dt, player_x, player_y, player_layer)
            if result == 'attack':
                print(f"Attacked by {entity.sprite_name}!")
            elif isinstance(result, str):
                self.pickups_queue.append(result)
            if not entity.active:
                self.world_entities.remove(entity)

    def draw_world_entities(self, screen, world_to_screen_func, camera_angle):
        """Draw all world entities with current camera params"""
        sorted_entities = sorted(self.world_entities, key=lambda e: e.layer)
        for entity in sorted_entities:
            # Pass zoom and current_visual_layer to the entity's draw method
            entity.draw(screen, self.sprite_manager, world_to_screen_func,
                        camera_angle, self.current_zoom, self.current_visual_layer)

    # ========== UNIFIED UPDATE METHOD ==========
    def update(self, dt, blocks, world_to_screen_func, camera_angle,
               player_world_x, player_world_y, player_layer, current_visual_layer):
        """
        Unified update - updates both projectiles AND world entities
        """
        # Update current visual layer for proper rendering
        self.current_visual_layer = current_visual_layer

        # Update projectiles (screen-based)
        self.update_projectiles(dt)

        # Update world entities
        self.update_world_entities(dt, player_world_x, player_world_y, player_layer)

        return len(self.projectiles) + len(self.world_entities)

    # ========== UNIFIED DRAW METHOD ==========
    def draw(self, screen, world_to_screen_func, camera_angle):
        """Draw both projectiles AND world entities"""
        self.draw_world_entities(screen, world_to_screen_func, camera_angle)
        self.draw_projectiles(screen)
        return len(self.projectiles) + len(self.world_entities)

    # ========== UTILITY METHODS ==========
    def get_pickups(self):
        pickups = self.pickups_queue.copy()
        self.pickups_queue.clear()
        return pickups

    def clear_all(self):
        self.projectiles.clear()
        self.world_entities.clear()

    def get_projectile_count(self):
        return len(self.projectiles)

    def get_entity_count(self):
        return len(self.world_entities)