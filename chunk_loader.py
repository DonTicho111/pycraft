# chunk_loader.py
"""
Real-time dynamic chunk loading system for infinite worlds.
Automatically generates new terrain as player explores.
"""

import math
from world_generator import InfiniteWorldGenerator


class DynamicChunkLoader:
    """
    Manages real-time chunk loading/unloading as player moves.
    Ensures smooth terrain generation without lag spikes.
    """

    def __init__(self, world_dict, generator, chunk_size=8):
        """
        Args:
            world_dict: Reference to game's layers dictionary
            generator: InfiniteWorldGenerator instance
            chunk_size: Blocks per chunk side (8x8 default)
        """
        self.world = world_dict  # Direct reference to game's layers{}
        self.generator = generator
        self.chunk_size = chunk_size

        self.loaded_chunks = set()  # (chunk_x, chunk_y) tuples
        self.last_player_chunk = None

        # Configuration
        self.load_radius = 4  # Chunks to keep loaded around player
        self.unload_radius = 6  # Unload chunks beyond this distance

        print(f"📦 Dynamic chunk loader initialized (radius: {self.load_radius})")

    def world_to_chunk(self, world_x, world_y):
        """Convert world coordinates to chunk coordinates."""
        chunk_x = int(world_x // (self.chunk_size * 16))  # Assuming 16 = base_cell_size
        chunk_y = int(world_y // (self.chunk_size * 16))
        return chunk_x, chunk_y

    def chunk_to_world(self, chunk_x, chunk_y):
        """Convert chunk coordinates to world block coordinates."""
        gx = chunk_x * self.chunk_size
        gy = chunk_y * self.chunk_size
        return gx, gy

    def is_chunk_loaded(self, chunk_x, chunk_y):
        """Check if chunk is already loaded."""
        return (chunk_x, chunk_y) in self.loaded_chunks

    def generate_chunk(self, chunk_x, chunk_y):
        """
        Generate a single chunk at (chunk_x, chunk_y).
        Adds terrain directly to self.world dictionary.
        """
        if self.is_chunk_loaded(chunk_x, chunk_y):
            return  # Already loaded

        # Get world coordinates for this chunk
        start_gx, start_gy = self.chunk_to_world(chunk_x, chunk_y)

        # Generate all columns in this chunk
        for local_x in range(self.chunk_size):
            for local_y in range(self.chunk_size):
                gx = start_gx + local_x
                gy = start_gy + local_y

                # Skip if column already exists (shouldn't happen, but safe)
                if (gx, gy) in self.world:
                    continue

                # Generate terrain column
                column, height = self.generator.generate_column(gx, gy)
                self.world[(gx, gy)] = column

                # Add tree if appropriate
                surface_block = column.get(height)
                if surface_block in (self.generator.GRASS, self.generator.DIRT):
                    if self.generator.should_place_tree(gx, gy, height):
                        self.generator.generate_tree(self.world, gx, gy, height)

        # Add caves for this chunk
        if self.generator._seeded_random(chunk_x, chunk_y, 8000) < 0.028:
            self.generator.generate_cave(self.world, start_gx + 4, start_gy + 4)

        # Mark chunk as loaded
        self.loaded_chunks.add((chunk_x, chunk_y))

    def unload_chunk(self, chunk_x, chunk_y):
        """
        Unload a chunk to free memory.
        WARNING: This removes terrain! Only call for distant chunks.
        """
        if not self.is_chunk_loaded(chunk_x, chunk_y):
            return

        # Get world coordinates
        start_gx, start_gy = self.chunk_to_world(chunk_x, chunk_y)

        # Remove all columns in this chunk
        for local_x in range(self.chunk_size):
            for local_y in range(self.chunk_size):
                gx = start_gx + local_x
                gy = start_gy + local_y
                self.world.pop((gx, gy), None)

        # Mark as unloaded
        self.loaded_chunks.discard((chunk_x, chunk_y))

    def update(self, player_world_x, player_world_y):
        """
        Main update function - call this every frame or every few frames.
        Automatically loads/unloads chunks based on player position.

        Args:
            player_world_x: Player's world X coordinate
            player_world_y: Player's world Y coordinate

        Returns:
            int: Number of new chunks generated this update
        """
        # Get player's current chunk
        player_chunk = self.world_to_chunk(player_world_x, player_world_y)
        chunk_x, chunk_y = player_chunk

        # Skip if player hasn't moved to new chunk
        if player_chunk == self.last_player_chunk:
            return 0

        self.last_player_chunk = player_chunk
        chunks_generated = 0

        # ──────────────────────────────────────────────────
        # LOAD CHUNKS: Generate terrain around player
        # ──────────────────────────────────────────────────
        for dx in range(-self.load_radius, self.load_radius + 1):
            for dy in range(-self.load_radius, self.load_radius + 1):
                target_chunk = (chunk_x + dx, chunk_y + dy)

                if not self.is_chunk_loaded(*target_chunk):
                    self.generate_chunk(*target_chunk)
                    chunks_generated += 1

        # ──────────────────────────────────────────────────
        # UNLOAD CHUNKS: Free memory for distant chunks
        # ──────────────────────────────────────────────────
        chunks_to_unload = []
        for loaded_chunk in self.loaded_chunks:
            lx, ly = loaded_chunk
            distance = max(abs(lx - chunk_x), abs(ly - chunk_y))

            if distance > self.unload_radius:
                chunks_to_unload.append(loaded_chunk)

        for chunk in chunks_to_unload:
            self.unload_chunk(*chunk)

        # Report activity
        if chunks_generated > 0:
            print(
                f"🌍 Generated {chunks_generated} new chunks at ({chunk_x}, {chunk_y}) | Total loaded: {len(self.loaded_chunks)}")

        if chunks_to_unload:
            print(f"🗑️  Unloaded {len(chunks_to_unload)} distant chunks")

        return chunks_generated

    def preload_area(self, center_world_x, center_world_y, radius=4):
        """
        Preload chunks in an area (for game startup).

        Args:
            center_world_x, center_world_y: World center point
            radius: Chunks to load in each direction
        """
        center_chunk = self.world_to_chunk(center_world_x, center_world_y)
        chunk_x, chunk_y = center_chunk

        print(f"📦 Preloading {(radius * 2 + 1) ** 2} chunks around spawn...")

        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                self.generate_chunk(chunk_x + dx, chunk_y + dy)

        print(f"✓ Preload complete: {len(self.loaded_chunks)} chunks ready")

    def get_stats(self):
        """Get loading statistics."""
        return {
            "loaded_chunks": len(self.loaded_chunks),
            "loaded_columns": len(self.world),
            "load_radius": self.load_radius,
            "unload_radius": self.unload_radius
        }


# ============================================================================
# SIMPLE INTEGRATION EXAMPLE
# ============================================================================

def example_integration():
    """
    Example showing how to integrate with your game.
    Copy this pattern into your main game file.
    """
    from collections import defaultdict
    from world_generator import InfiniteWorldGenerator

    # Initialize
    layers = defaultdict(dict)
    generator = InfiniteWorldGenerator(seed=12345)
    loader = DynamicChunkLoader(layers, generator)

    # Preload spawn area
    spawn_x, spawn_y, spawn_layer = generator.get_spawn_location()
    loader.preload_area(spawn_x, spawn_y, radius=4)

    # Simulate player movement
    player_x, player_y = spawn_x, spawn_y

    print("\n🎮 Simulating player movement...\n")

    # Player walks east
    for i in range(100):
        player_x += 32  # Move 32 units each step

        # Update chunks (this is what you add to your game loop!)
        new_chunks = loader.update(player_x, player_y)

        if new_chunks > 0:
            print(f"  Step {i}: Player at ({player_x:.0f}, {player_y:.0f})")

    stats = loader.get_stats()
    print(f"\n✓ Final stats: {stats}")
    print(f"✓ Total terrain generated: {len(layers)} columns")


if __name__ == "__main__":
    print("=== Testing Dynamic Chunk Loader ===\n")
    example_integration()