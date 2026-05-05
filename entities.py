# entities.py
import pygame
import math

from main import *  # Import globals from main, adjust as needed

entities = []  # Global list, or make class

class Entity:
    def __init__(self, x, y, layer, size, color, vx=0, vy=0, dmg=0, lifetime=5.0, is_projectile=False):
        self.x = x
        self.y = y
        self.layer = layer
        self.size = size
        self.color = color
        self.vx = vx
        self.vy = vy
        self.vertical_velocity = 0.0
        self.dmg = dmg
        self.lifetime = lifetime if is_projectile else -1  # -1 infinite
        self.is_projectile = is_projectile
        self.visual_offset = 0.0

    def update(self, dt):
        if self.lifetime > 0:
            self.lifetime -= dt
            if self.lifetime <= 0:
                entities.remove(self)
                return

        # Horizontal movement
        nx = self.x + self.vx * dt
        ny = self.y + self.vy * dt

        # Collision check similar to player
        if not self.check_collision(nx, self.y):
            self.x = nx
        else:
            if self.is_projectile:
                entities.remove(self)
                return
            self.vx = 0

        if not self.check_collision(self.x, ny):
            self.y = ny
        else:
            if self.is_projectile:
                entities.remove(self)
                return
            self.vy = 0

        # Gravity
        if not self.on_ground():
            self.vertical_velocity -= GRAVITY * dt
            self.visual_offset += self.vertical_velocity * dt
            if self.visual_offset < 0:
                self.land()

        # Check mob collisions if projectile
        if self.is_projectile:
            for mob in mobs:  # from mobs.py
                if math.hypot(self.x - mob.x, self.y - mob.y) < self.size + mob.size:
                    mob.health -= self.dmg
                    if mob.health <= 0:
                        mob.die()
                    entities.remove(self)
                    break

    def land(self):
        # Similar to player landing
        candidate_layers = []
        r = self.size
        for gx in range(int((self.x - r) // base_cell_size), int((self.x + r) // base_cell_size) + 1):
            for gy in range(int((self.y - r) // base_cell_size), int((self.y + r) // base_cell_size) + 1):
                col = layers.get((gx, gy))
                if col:
                    candidate_layers.extend([l for l in col.keys() if l < self.layer])
        ground = max(candidate_layers, default=0) if candidate_layers else 0
        new_layer = ground + 1
        if new_layer < self.layer and not self.check_collision(self.x, self.y, new_layer):
            self.layer = new_layer
        self.visual_offset = 0.0
        self.vertical_velocity = 0.0

    def on_ground(self):
        return self.check_collision(self.x, self.y, self.layer - 1, check_below=True)

    def check_collision(self, nx, ny, check_layer=None, check_below=False):
        if check_layer is None:
            check_layer = self.layer
        r = self.size
        gx_min = int((nx - r) // base_cell_size)
        gx_max = int((nx + r) // base_cell_size)
        gy_min = int((ny - r) // base_cell_size)
        gy_max = int((ny + r) // base_cell_size)
        for gx in range(gx_min, gx_max + 1):
            for gy in range(gy_min, gy_max + 1):
                col = layers.get((gx, gy))
                if col and check_layer in col:
                    bx = gx * base_cell_size
                    by = gy * base_cell_size
                    closest_x = clamp(nx, bx, bx + base_cell_size)
                    closest_y = clamp(ny, by, by + base_cell_size)
                    dist_sq = (nx - closest_x)**2 + (ny - closest_y)**2
                    if dist_sq < r**2:
                        return True
        return False

    def draw(self):
        # Similar to player draw
        layer_offset = self.layer + (self.visual_offset / LAYER_PIXEL_HEIGHT)
        sx, sy = world_to_screen(self.x, self.y, layer_offset)
        layer_diff = abs(layer_offset - current_visual_layer)
        depth_scale = max(MIN_DEPTH_SCALE, 1.0 - layer_diff * DEPTH_SCALE_STEP)
        scaled_size = self.size * 2 * zoom * depth_scale
        pygame.draw.circle(screen, self.color, (int(sx), int(sy)), int(scaled_size / 2))

def update_entities(dt):
    for ent in entities[:]:
        ent.update(dt)

def draw_entities():
    for ent in entities:
        ent.draw()

def shoot_projectile(item_name):
    mx, my = pygame.mouse.get_pos()
    wx, wy = screen_to_world(mx, my)
    dx = wx - player_world_x
    dy = wy - player_world_y
    dist = math.hypot(dx, dy)
    if dist == 0:
        return

    speed = 300  # pixels/sec
    vx = (dx / dist) * speed
    vy = (dy / dist) * speed

    item = items[item_name]
    color = item['proj_color']
    dmg = item['dmg']
    multi = item['multiplier']
    dmg *= multi  # Base dmg * multi

    # Shoot from head level
    head_layer = player_layer + PLAYER_HEIGHT_LAYERS - 1
    ent = Entity(player_world_x, player_world_y, head_layer, 5, color, vx, vy, dmg, is_projectile=True)
    entities.append(ent)