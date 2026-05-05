import pygame
import os


class TextureLoader:
    def __init__(self, texture_dir="pngs", texture_size=32):
        self.texture_dir = texture_dir
        self.texture_size = texture_size
        self.textures = {}
        self.scaled_cache = {}

    def load_all_textures(self):
        """Load all block textures from PNG files"""
        print("Loading textures from PNG files...")

        # Default fallback texture (magenta)
        fallback = pygame.Surface((self.texture_size, self.texture_size))
        fallback.fill((255, 0, 255))

        # Load all block_XX.png files
        for block_id in range(1, 57):  # 1-56
            filename = f"block_{block_id:02d}.png"
            filepath = os.path.join(self.texture_dir, filename)

            try:
                if os.path.exists(filepath):
                    texture = pygame.image.load(filepath).convert_alpha()
                    # Ensure correct size
                    if texture.get_size() != (self.texture_size, self.texture_size):
                        texture = pygame.transform.scale(texture,
                                                         (self.texture_size, self.texture_size))
                    self.textures[block_id] = texture
                    print(f"✓ Loaded block {block_id}")
                else:
                    print(f"⚠ Missing {filename}, using fallback")
                    self.textures[block_id] = fallback
            except Exception as e:
                print(f"✗ Failed to load block {block_id}: {e}")
                self.textures[block_id] = fallback

        print(f"✓ Loaded {len(self.textures)} textures")
        return self.textures

    def get_texture(self, block_id, scale=1.0, rotation=0):
        """Get texture with optional scaling and rotation (cached)"""
        if block_id not in self.textures:
            return None

        if scale == 1.0 and rotation == 0:
            return self.textures[block_id]

        # Cache scaled/rotated versions
        cache_key = (block_id, scale, rotation)
        if cache_key not in self.scaled_cache:
            texture = self.textures[block_id]

            if scale != 1.0:
                new_size = (int(texture.get_width() * scale),
                            int(texture.get_height() * scale))
                texture = pygame.transform.scale(texture, new_size)

            if rotation != 0:
                texture = pygame.transform.rotate(texture, rotation)

            self.scaled_cache[cache_key] = texture

        return self.scaled_cache[cache_key]

    def preload_scales(self, scales=[0.5, 0.75, 1.0, 1.25, 1.5, 2.0]):
        """Pre-cache common scales for better performance"""
        print("Pre-caching texture scales...")
        for block_id in self.textures:
            for scale in scales:
                self.get_texture(block_id, scale)
        print("✓ Pre-caching complete")