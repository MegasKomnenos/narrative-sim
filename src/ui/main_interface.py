import tkinter as tk
from tkinter import ttk, scrolledtext
from typing import Dict, Any

class MainInterface:
    def __init__(self, simulation):
        self.simulation = simulation
        self.root = tk.Tk()
        self.root.title("Narrative World Simulation")
        self.root.geometry("1200x800")
        
        # Track changes for highlighting
        self.previous_modules = set()
        self.current_turn_events = []
        self.all_events = []
        self.current_turn = 0
        
        self.setup_ui()
        self.update_display()
    
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Control panel
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.play_button = ttk.Button(control_frame, text="▶ Play", command=self.toggle_simulation)
        self.play_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.step_button = ttk.Button(control_frame, text="Step", command=self.step_simulation)
        self.step_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.save_button = ttk.Button(control_frame, text="Save", command=self.save_state)
        self.save_button.pack(side=tk.LEFT, padx=(0, 5))
        
        # Turn counter
        self.turn_label = ttk.Label(control_frame, text="Turn: 0")
        self.turn_label.pack(side=tk.RIGHT)
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Overview tab
        overview_frame = ttk.Frame(notebook)
        notebook.add(overview_frame, text="Overview")
        self.setup_overview_tab(overview_frame)
        
        # World State tab
        world_frame = ttk.Frame(notebook)
        notebook.add(world_frame, text="World State")
        self.setup_world_tab(world_frame)
        
        # Characters tab
        characters_frame = ttk.Frame(notebook)
        notebook.add(characters_frame, text="Characters")
        self.setup_characters_tab(characters_frame)
        
        # Events tab
        events_frame = ttk.Frame(notebook)
        notebook.add(events_frame, text="Events")
        self.setup_events_tab(events_frame)
        
        self.is_playing = False
    
    def setup_overview_tab(self, parent):
        # Current turn info
        self.turn_info_frame = ttk.Frame(parent)
        self.turn_info_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.current_turn_label = ttk.Label(self.turn_info_frame, text="Turn 0", font=("Arial", 14, "bold"))
        self.current_turn_label.pack(side=tk.LEFT)
        
        self.new_events_label = ttk.Label(self.turn_info_frame, text="", font=("Arial", 10), foreground="red")
        self.new_events_label.pack(side=tk.RIGHT)
        
        # Create resizable paned window
        paned = ttk.PanedWindow(parent, orient=tk.VERTICAL)
        paned.pack(fill=tk.BOTH, expand=True)
        
        # Active modules section
        modules_frame = ttk.Frame(paned)
        paned.add(modules_frame, weight=3)
        
        ttk.Label(modules_frame, text="Active Narrative Modules", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(5, 5))
        self.modules_text = scrolledtext.ScrolledText(modules_frame, wrap=tk.WORD)
        self.modules_text.pack(fill=tk.BOTH, expand=True, pady=(0, 5))
        
        # Recent changes section
        changes_frame = ttk.Frame(paned)
        paned.add(changes_frame, weight=1)
        
        ttk.Label(changes_frame, text="This Turn's Changes", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(5, 5))
        self.changes_text = scrolledtext.ScrolledText(changes_frame, wrap=tk.WORD)
        self.changes_text.pack(fill=tk.BOTH, expand=True, pady=(0, 5))
        
        # Quick stats
        stats_frame = ttk.Frame(paned)
        paned.add(stats_frame, weight=1)
        
        ttk.Label(stats_frame, text="World Status", font=("Arial", 12, "bold")).pack(anchor=tk.W)
        self.stats_text = tk.Text(stats_frame, wrap=tk.WORD)
        self.stats_text.pack(fill=tk.BOTH, expand=True)
    
    def setup_world_tab(self, parent):
        ttk.Label(parent, text="World State Details", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(0, 5))
        
        self.world_text = scrolledtext.ScrolledText(parent, wrap=tk.WORD)
        self.world_text.pack(fill=tk.BOTH, expand=True)
    
    def setup_characters_tab(self, parent):
        ttk.Label(parent, text="Character Information", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(0, 5))
        
        self.characters_text = scrolledtext.ScrolledText(parent, wrap=tk.WORD)
        self.characters_text.pack(fill=tk.BOTH, expand=True)
    
    def setup_events_tab(self, parent):
        ttk.Label(parent, text="Event Log", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(0, 5))
        
        self.events_text = scrolledtext.ScrolledText(parent, wrap=tk.WORD)
        self.events_text.pack(fill=tk.BOTH, expand=True)
    
    def toggle_simulation(self):
        self.is_playing = not self.is_playing
        if self.is_playing:
            self.play_button.config(text="⏸ Pause")
            self.run_simulation()
        else:
            self.play_button.config(text="▶ Play")
    
    def run_simulation(self):
        if self.is_playing:
            self.step_simulation()
            self.root.after(2000, self.run_simulation)  # Run every 2 seconds
    
    def step_simulation(self):
        # Clear current turn events
        self.current_turn_events = []
        
        # Capture state before step
        old_modules = set(self.simulation.module_engine.active_modules.keys())
        old_turn = self.simulation.world_manager.current_state.turn_number
        
        # Execute step
        self.simulation.step()
        
        # Update current turn
        self.current_turn = self.simulation.world_manager.current_state.turn_number
        
        # Log events from simulation
        if hasattr(self.simulation, 'turn_events'):
            for event in self.simulation.turn_events:
                self.log_event(event)
        
        self.update_display()
    
    def save_state(self):
        self.simulation.save_state()
        self.log_event("Game state saved")
    
    def update_display(self):
        # Update turn counter
        turn = self.simulation.world_manager.current_state.turn_number
        self.turn_label.config(text=f"Turn: {turn}")
        
        # Update overview tab
        self.update_overview()
        self.update_world_state()
        self.update_characters()
        
        # Update turn-specific info
        self.update_turn_changes()
    
    def update_overview(self):
        # Update turn info
        turn = self.simulation.world_manager.current_state.turn_number
        self.current_turn_label.config(text=f"Turn {turn}")
        
        # Update active modules
        self.modules_text.delete(1.0, tk.END)
        
        active_modules = self.simulation.module_engine.get_active_modules_summary()
        current_modules = set(self.simulation.module_engine.active_modules.keys())
        new_modules = current_modules - self.previous_modules
        
        if active_modules:
            for module in active_modules:
                module_id = None
                for mid, mdef in self.simulation.module_engine.module_definitions.items():
                    if mdef['name'] == module['name']:
                        module_id = mid
                        break
                
                # Highlight new modules
                if module_id in new_modules:
                    self.modules_text.insert(tk.END, f"🆕 NEW: {module['name']}\n", "new_module")
                else:
                    self.modules_text.insert(tk.END, f"📖 {module['name']}\n")
                
                self.modules_text.insert(tk.END, f"   {module['current_scene']}\n")
                
                for role, names in module['characters'].items():
                    if names:
                        self.modules_text.insert(tk.END, f"   {role.title()}: {', '.join(names)}\n")
                self.modules_text.insert(tk.END, "\n")
        else:
            self.modules_text.insert(tk.END, "No active narrative modules")
        
        # Configure text tags for highlighting
        self.modules_text.tag_configure("new_module", foreground="red", font=("Arial", 10, "bold"))
        
        # Update previous modules for next comparison
        self.previous_modules = current_modules.copy()
        
        # Update stats with change indicators
        self.stats_text.delete(1.0, tk.END)
        state = self.simulation.world_manager.current_state
        stats = f"""Economy Health: {state.economy_health}/100
Political Stability: {state.political_stability}/100
Social Cohesion: {state.social_cohesion}/100
Mayor Approval: {state.mayor_approval}/100
Public Interest: {state.public_interest}/100
Conspiracy Evidence: {state.conspiracy_evidence}/100
Town Budget: ${state.town_budget:,}
Revelation Active: {'Yes' if state.revelation_active else 'No'}
Truth Revealed: {'Yes' if state.truth_revealed else 'No'}"""
        self.stats_text.insert(tk.END, stats)
    
    def update_world_state(self):
        self.world_text.delete(1.0, tk.END)
        state = self.simulation.world_manager.current_state
        
        world_info = f"""=== WORLD STATE DETAILS ===

POLITICAL SITUATION:
• Mayor Approval Rating: {state.mayor_approval}%
• Political Stability: {state.political_stability}%
• Election Season: {'Yes' if state.election_season else 'No'}
• Election Active: {'Yes' if state.election_active else 'No'}

ECONOMIC CONDITIONS:
• Economy Health: {state.economy_health}%
• Town Budget: ${state.town_budget:,}

SOCIAL CLIMATE:
• Social Cohesion: {state.social_cohesion}%
• Public Interest Level: {state.public_interest}%

CONSPIRACY STATUS:
• Evidence Accumulated: {state.conspiracy_evidence}%
• Investigation Active: {'Yes' if state.revelation_active else 'No'}
• Truth Revealed: {'Yes' if state.truth_revealed else 'No'}

CURRENT TURN: {state.turn_number}
"""
        self.world_text.insert(tk.END, world_info)
    
    def update_characters(self):
        self.characters_text.delete(1.0, tk.END)
        
        characters_info = "=== CHARACTER ROSTER ===\n\n"
        
        # Group characters by role
        roles = {}
        for character in self.simulation.character_system.characters.values():
            role = character.role
            if role not in roles:
                roles[role] = []
            roles[role].append(character)
        
        for role, chars in roles.items():
            characters_info += f"{role.upper().replace('_', ' ')}:\n"
            for char in chars:
                characters_info += f"• {char.name} ({char.location})\n"
                characters_info += f"  Traits: Ambition {char.traits.get('ambition', 0)}, "
                characters_info += f"Charisma {char.traits.get('charisma', 0)}, "
                characters_info += f"Integrity {char.traits.get('integrity', 0)}\n"
            characters_info += "\n"
        
        self.characters_text.insert(tk.END, characters_info)
    
    def update_turn_changes(self):
        """Update the changes section with current turn events only"""
        self.changes_text.delete(1.0, tk.END)
        
        # Show only current turn events
        if self.current_turn_events:
            for event in self.current_turn_events:
                self.changes_text.insert(tk.END, f"{event}\n")
        else:
            self.changes_text.insert(tk.END, "No new events this turn")
    
    def format_event(self, event):
        """Format an event dictionary as human-readable text"""
        if isinstance(event, dict):
            event_type = event.get('type', 'unknown')
            title = event.get('title', 'Unknown Event')
            description = event.get('description', '')
            characters = event.get('characters', [])
            world_changes = event.get('world_changes', {})
            
            # Format the main event
            if event_type == 'module_activation':
                text = f"📖 NEW: {title}"
            elif event_type == 'module_progression':
                text = f"🔄 {title}"
            elif event_type == 'module_completion':
                text = f"✅ {title}"
            elif event_type == 'world_change':
                text = f"🌍 {title}"
            else:
                text = f"• {title}"
            
            if description:
                text += f"\n   {description}"
            
            if characters:
                text += f"\n   Characters: {', '.join(characters)}"
            
            if world_changes:
                changes = []
                for key, value in world_changes.items():
                    if isinstance(value, (int, float)):
                        changes.append(f"{key.replace('_', ' ').title()}: {value:+}")
                    else:
                        changes.append(f"{key.replace('_', ' ').title()}: {value}")
                if changes:
                    text += f"\n   Changes: {', '.join(changes)}"
            
            return text
        else:
            return str(event)
    
    def log_event(self, event_text):
        """Log an event to both the events tab and turn changes"""
        turn = self.simulation.world_manager.current_state.turn_number
        
        # Format the event if it's a dictionary
        formatted_event = self.format_event(event_text)
        full_event = f"Turn {turn}: {formatted_event}"
        
        # Add to events tab
        self.events_text.insert(tk.END, f"{full_event}\n\n")
        self.events_text.see(tk.END)
        
        # Add to current turn events
        self.current_turn_events.append(formatted_event)
        
        # Add to all events history
        self.all_events.append(full_event)
        
        # Keep only recent events in history
        if len(self.all_events) > 100:
            self.all_events = self.all_events[-100:]
    
    def run(self):
        self.root.mainloop()