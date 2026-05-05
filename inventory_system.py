# inventory_system.py - Tkinter-based inventory window
import tkinter as tk
from tkinter import ttk, messagebox
import pygame
import threading
import queue

from inventory_system import create_inventory_manager
class InventoryWindow:
    """Tkinter window for inventory management"""

    def __init__(self, block_surfaces, toolbar_callback=None):
        self.block_surfaces = block_surfaces
        self.toolbar_callback = toolbar_callback
        self.root = None
        self.is_open = False
        self.update_queue = queue.Queue()

        # Inventory data (999 of everything)
        self.block_counts = {}
        self.item_counts = {}
        self.init_inventory()

        # Build all items
        self.all_items = self.build_all_items()
        self.current_category = "Blocks"
        self.selected_item = None

    def init_inventory(self):
        """Initialize with 999 of every block and item"""
        # All blocks (1-56) with 999
        for block_id in range(1, 57):
            self.block_counts[block_id] = 999

        # All items with 999
        items = ['stick', 'rock', 'stone', 'egg', 'corn_cob', 'tomato', 'mushroom',
                 'gold_nugget', 'mollusk_shell', 'pineapple', 'coconut', 'coca_leaf',
                 'jalapeno', 'stone_axe', 'stone_pickaxe', 'shovel', 'hoe', 'sword']
        for item in items:
            self.item_counts[item] = 999

    def build_all_items(self):
        """Build complete list of all inventory items"""
        block_names = {
            1: "Dirt", 2: "Grass", 3: "Stone", 4: "Wood Log", 5: "Brick", 6: "Leaves",
            7: "Sand", 8: "Cyan", 9: "Water", 10: "Glass", 11: "Wood Planks", 12: "Bedrock",
            13: "Dark Stone", 14: "Cobblestone", 15: "Iron Ore", 16: "Coal Ore", 17: "Diamond Ore",
            18: "Emerald Ore", 19: "Gold Ore", 20: "Torch", 21: "Copper Ore", 22: "Lapis Ore",
            23: "Salt", 24: "Snow", 25: "Snow Grass", 26: "Obsidian", 27: "Lava", 28: "Quicksand",
            29: "Stone Brick", 30: "Ladder", 31: "Gunpowder Ore", 32: "Fireplace", 33: "Chest",
            34: "Crafting Table", 35: "Furnace", 36: "Gold Block", 37: "Iron Block", 38: "Diamond Block",
            39: "Melon", 40: "Pumpkin", 41: "Watermelon", 42: "Pineapple", 43: "Coconut", 44: "Bush",
            45: "Cactus", 46: "Gravel", 47: "Sponge", 48: "Dark Sponge", 49: "Red Mushroom",
            50: "Gray Mushroom", 51: "Brown Mushroom", 52: "Blue Mushroom", 53: "Sunflower",
            54: "Marine Shell", 55: "Small Stone", 56: "Sandstone"
        }

        items = []

        # Blocks category
        for block_id in range(1, 57):
            items.append({
                'type': 'block',
                'id': block_id,
                'name': block_names.get(block_id, f"Block {block_id}"),
                'category': 'Blocks'
            })

        # Items category
        item_names = {
            'stick': "Stick", 'rock': "Rock", 'stone': "Stone", 'egg': "Egg",
            'corn_cob': "Corn Cob", 'tomato': "Tomato", 'mushroom': "Mushroom",
            'gold_nugget': "Gold Nugget", 'mollusk_shell': "Mollusk Shell",
            'pineapple': "Pineapple", 'coconut': "Coconut", 'coca_leaf': "Coca Leaf",
            'jalapeno': "Jalapeno", 'stone_axe': "Stone Axe", 'stone_pickaxe': "Stone Pickaxe",
            'shovel': "Shovel", 'hoe': "Hoe", 'sword': "Sword"
        }
        for item_id, item_name in item_names.items():
            items.append({
                'type': 'item',
                'id': item_id,
                'name': item_name,
                'category': 'Items'
            })

        # Animals category
        animals = ['chicken', 'cow', 'pig', 'sheep', 'horse', 'dog', 'cat',
                   'turtle', 'lizard', 'snake', 'fish', 'bee', 'octopus', 'shark']
        for animal in animals:
            items.append({
                'type': 'animal',
                'id': animal,
                'name': f"{animal.capitalize()} Spawn Egg",
                'category': 'Animals'
            })

        # Creatures category
        creatures = ['spider', 'scorpion', 'giant_scorpion', 'dragon', 'unicorn',
                     'fairy', 'alien', 'gray_alien', 'mermaid']
        for creature in creatures:
            items.append({
                'type': 'creature',
                'id': creature,
                'name': f"{creature.capitalize()} Spawn Egg",
                'category': 'Creatures'
            })

        # Vehicles category
        vehicles = ['boat', 'cart', 'hot_air_balloon', 'plane']
        for vehicle in vehicles:
            items.append({
                'type': 'vehicle',
                'id': vehicle,
                'name': vehicle.replace('_', ' ').capitalize(),
                'category': 'Vehicles'
            })

        return items

    def create_tkinter_window(self):
        """Create and configure the tkinter window"""
        self.root = tk.Tk()
        self.root.title("Inventory - 999 of Everything!")
        self.root.geometry("900x700")
        self.root.configure(bg='#2b2b2b')

        # Set window icon (optional)
        try:
            self.root.iconbitmap('icon.ico')
        except:
            pass

        # Handle window close event
        self.root.protocol("WM_DELETE_WINDOW", self.hide_window)

        # Bind escape key to hide window
        self.root.bind('<Escape>', lambda e: self.hide_window())

        # Create main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)

        # Title
        title_label = tk.Label(main_frame, text="INVENTORY",
                               font=('Arial', 24, 'bold'),
                               fg='#ffd700', bg='#2b2b2b')
        title_label.grid(row=0, column=0, pady=(0, 10))

        # Subtitle
        subtitle = tk.Label(main_frame, text="999 of every block and item!",
                            font=('Arial', 10), fg='#888888', bg='#2b2b2b')
        subtitle.grid(row=1, column=0, pady=(0, 10))

        # Category buttons frame
        category_frame = ttk.Frame(main_frame)
        category_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        categories = ["Blocks", "Items", "Animals", "Creatures", "Vehicles"]
        self.category_buttons = {}

        for i, category in enumerate(categories):
            btn = tk.Button(category_frame, text=category,
                            font=('Arial', 11),
                            bg='#3c3f41', fg='white',
                            activebackground='#4a4d4f',
                            padx=20, pady=5,
                            command=lambda c=category: self.change_category(c))
            btn.grid(row=0, column=i, padx=5)
            self.category_buttons[category] = btn

        # Highlight first category
        self.change_category("Blocks")

        # Create notebook (tabbed interface) for items
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))

        # Create frames for each category
        self.category_frames = {}
        self.treeviews = {}

        for category in categories:
            frame = ttk.Frame(self.notebook)
            self.notebook.add(frame, text=category)
            self.category_frames[category] = frame

            # Create Treeview for items
            columns = ('id', 'name', 'quantity', 'description')
            tree = ttk.Treeview(frame, columns=columns, show='tree headings', height=20)

            # Define headings
            tree.heading('#0', text='Icon')
            tree.heading('id', text='ID')
            tree.heading('name', text='Name')
            tree.heading('quantity', text='Quantity')
            tree.heading('description', text='Description')

            # Set column widths
            tree.column('#0', width=60, anchor='center')
            tree.column('id', width=80, anchor='center')
            tree.column('name', width=200)
            tree.column('quantity', width=100, anchor='center')
            tree.column('description', width=300)

            # Add scrollbar
            scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)

            tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
            scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

            frame.columnconfigure(0, weight=1)
            frame.rowconfigure(0, weight=1)

            # Bind selection event
            tree.bind('<<TreeviewSelect>>', self.on_item_selected)

            self.treeviews[category] = tree

        # Populate the current category
        self.populate_category("Blocks")

        # Selected item info frame
        info_frame = ttk.Frame(main_frame, relief=tk.RAISED, borderwidth=1)
        info_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        self.selected_label = tk.Label(info_frame, text="No item selected",
                                       font=('Arial', 12), fg='#ffd700',
                                       bg='#2b2b2b', wraplength=800)
        self.selected_label.pack(pady=10)

        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, pady=(0, 10))

        select_btn = tk.Button(button_frame, text="SELECT ITEM",
                               font=('Arial', 12, 'bold'),
                               bg='#4CAF50', fg='white',
                               padx=30, pady=10,
                               command=self.select_current_item)
        select_btn.grid(row=0, column=0, padx=10)

        close_btn = tk.Button(button_frame, text="CLOSE (ESC)",
                              font=('Arial', 12),
                              bg='#f44336', fg='white',
                              padx=30, pady=10,
                              command=self.hide_window)
        close_btn.grid(row=0, column=1, padx=10)

        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready - 999 of every item!")
        status_bar = tk.Label(main_frame, textvariable=self.status_var,
                              bd=1, relief=tk.SUNKEN, anchor=tk.W,
                              bg='#2b2b2b', fg='#888888')
        status_bar.grid(row=6, column=0, sticky=(tk.W, tk.E))

        # Center window on screen
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (self.root.winfo_width() // 2)
        y = (self.root.winfo_screenheight() // 2) - (self.root.winfo_height() // 2)
        self.root.geometry(f'+{x}+{y}')

    def change_category(self, category):
        """Change the current category and update buttons"""
        self.current_category = category

        # Update button styles
        for cat, btn in self.category_buttons.items():
            if cat == category:
                btn.configure(bg='#4a6a8a', fg='#ffd700')
            else:
                btn.configure(bg='#3c3f41', fg='white')

        # Switch notebook tab
        for i, cat in enumerate(self.category_frames.keys()):
            if cat == category:
                self.notebook.select(i)
                break

        # Populate the treeview
        self.populate_category(category)

    def populate_category(self, category):
        """Populate the treeview with items from the selected category"""
        tree = self.treeviews[category]

        # Clear existing items
        for item in tree.get_children():
            tree.delete(item)

        # Get items for this category
        category_items = [item for item in self.all_items if item['category'] == category]

        for item in category_items:
            # Get quantity
            if item['type'] == 'block':
                quantity = self.block_counts.get(item['id'], 0)
            else:
                quantity = self.item_counts.get(item['id'], 0)

            # Get description
            description = self.get_description(item)

            # Insert item
            tree.insert('', 'end',
                        values=(item['id'], item['name'], f"{quantity}", description),
                        tags=('item',))

            # Set tag for coloring
            tree.tag_configure('item', background='#3c3f41', foreground='white')

    def get_description(self, item):
        """Get description for an item"""
        if item['type'] == 'block':
            return "Building material - Can be placed in the world"
        elif item['type'] == 'item':
            return "Usable item - Can be consumed or used as tool"
        elif item['type'] == 'animal':
            return "Spawn egg - Creates a passive animal"
        elif item['type'] == 'creature':
            return "Spawn egg - Creates a creature (may be hostile)"
        else:
            return "Vehicle - Right click to ride"

    def on_item_selected(self, event):
        """Handle item selection in treeview"""
        selection = event.widget.selection()
        if selection:
            item_values = event.widget.item(selection[0])['values']
            if item_values:
                item_id = item_values[0]
                item_name = item_values[1]
                quantity = item_values[2]

                # Find the full item data
                for item in self.all_items:
                    if item['id'] == item_id and item['category'] == self.current_category:
                        self.selected_item = item
                        self.selected_label.config(
                            text=f"Selected: {item['name']} (ID: {item_id}) | Quantity: {quantity}\n"
                                 f"Type: {item['type'].upper()} - {self.get_description(item)}"
                        )
                        break

    def select_current_item(self):
        """Select the current item and notify the game"""
        if self.selected_item:
            if self.toolbar_callback:
                self.toolbar_callback(self.selected_item['id'])
            self.status_var.set(f"Selected: {self.selected_item['name']}")
            self.hide_window()
        else:
            messagebox.showwarning("No Selection", "Please select an item first!")

    def show_window(self):
        """Show the inventory window"""
        if self.root is None:
            # Create window in a separate thread
            self.root = tk.Tk()
            self.create_tkinter_window()

        # Refresh the current category
        self.populate_category(self.current_category)

        # Show window
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()
        self.is_open = True

        # Process tkinter events
        self.root.update()

    def hide_window(self):
        """Hide the inventory window"""
        if self.root:
            self.root.withdraw()
            self.is_open = False

    def toggle_window(self):
        """Toggle inventory window visibility"""
        if self.is_open:
            self.hide_window()
        else:
            self.show_window()

    def update_inventory(self):
        """Update the inventory display (call this periodically)"""
        if self.is_open and self.root:
            # Refresh current category
            self.populate_category(self.current_category)
            self.root.update()

    def add_block(self, block_id, count=1):
        """Add blocks to inventory"""
        if block_id in self.block_counts:
            self.block_counts[block_id] += count
        else:
            self.block_counts[block_id] = count

        if self.is_open:
            self.populate_category(self.current_category)

    def remove_block(self, block_id, count=1):
        """Remove blocks from inventory"""
        if block_id in self.block_counts:
            self.block_counts[block_id] = max(0, self.block_counts[block_id] - count)
            if self.block_counts[block_id] == 0:
                del self.block_counts[block_id]

            if self.is_open:
                self.populate_category(self.current_category)
            return True
        return False

    def add_item(self, item_name, count=1):
        """Add items to inventory"""
        if item_name in self.item_counts:
            self.item_counts[item_name] += count
        else:
            self.item_counts[item_name] = count

        if self.is_open:
            self.populate_category(self.current_category)

    def remove_item(self, item_name, count=1):
        """Remove items from inventory"""
        if item_name in self.item_counts:
            self.item_counts[item_name] = max(0, self.item_counts[item_name] - count)
            if self.item_counts[item_name] == 0:
                del self.item_counts[item_name]

            if self.is_open:
                self.populate_category(self.current_category)
            return True
        return False

    def get_selected_block(self):
        """Get the currently selected block ID"""
        if self.selected_item and self.selected_item['type'] == 'block':
            return self.selected_item['id']
        return None

    def get_block_count(self, block_id):
        """Get count of specific block"""
        return self.block_counts.get(block_id, 0)

    def get_item_count(self, item_name):
        """Get count of specific item"""
        return self.item_counts.get(item_name, 0)


class InventoryManager:
    """Main inventory manager that integrates with pygame"""

    def __init__(self, block_surfaces):
        self.inventory_window = None
        self.block_surfaces = block_surfaces
        self.current_block = 2  # Default to grass
        self.last_update = 0

    def initialize(self, toolbar_callback=None):
        """Initialize the inventory window"""
        self.inventory_window = InventoryWindow(self.block_surfaces, toolbar_callback)
        return self.inventory_window

    def update(self):
        """Update inventory (call this in game loop)"""
        if self.inventory_window and self.inventory_window.is_open:
            # Process tkinter events
            try:
                self.inventory_window.root.update()
            except:
                pass

    def toggle(self):
        """Toggle inventory window"""
        if self.inventory_window:
            self.inventory_window.toggle_window()

    def is_open(self):
        """Check if inventory is open"""
        return self.inventory_window and self.inventory_window.is_open

    def select_block(self, block_id):
        """Select a block for toolbar"""
        self.current_block = block_id
        print(f"Selected block: {block_id}")

    def get_current_block(self):
        """Get currently selected block"""
        return self.current_block


# Convenience function to create inventory manager
def create_inventory_manager(block_surfaces, toolbar_callback=None):
    """Create and return an inventory manager"""
    manager = InventoryManager(block_surfaces)
    manager.initialize(toolbar_callback)
    return manager