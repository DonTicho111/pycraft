# Add these to your main planetb.py

# Import new systems
from entities import EntityManager
from entity_spawner import EntitySpawner

# Initialize at startup (after world generation)
entity_manager = EntityManager()
entity_spawner = EntitySpawner(entity_manager)

# Track tree positions for egg spawning
trees_positions = []  # Store (x, y, layer) of trees when generated

# During world generation, when you place a tree:
# trees_positions.append((tree_x, tree_y, tree_layer))

# In main game loop, after updating player:
# Update entities
entity_manager.update(dt, player_world_x, player_world_y, player_layer)
entity_spawner.update(dt, player_world_x, player_world_y, player_layer, layers, trees_positions)

# Draw entities after blocks but before UI
entity_manager.draw(screen, world_to_screen, camera_angle)

# Check for item pickups
pickups = entity_manager.get_pickups()
for item in pickups:
    print(f"Picked up: {item}")
    # Add to inventory
    # inventory.add_item(item)