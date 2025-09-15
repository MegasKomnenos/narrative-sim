import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.core.world_state import WorldStateManager
from src.core.character_system import CharacterSystem
from src.core.module_engine import ModuleEngine
from src.core.event_system import EventSystem, NarrativeEvent
# Characters now loaded from JSON

class NarrativeSimulation:
    def __init__(self):
        self.world_manager = WorldStateManager()
        self.character_system = CharacterSystem()
        self.module_engine = ModuleEngine(self.world_manager, self.character_system)
        self.event_system = EventSystem()
        self.turn_events = []
        
        self.initialize_world()
    
    def initialize_world(self):
        # Characters and modules loaded automatically from JSON configs
        
        # Set initial world state for conspiracy emergence
        self.world_manager.current_state.election_season = False  # Start without election
        self.world_manager.current_state.economy_health = 55      # Moderate economy
        self.world_manager.current_state.social_cohesion = 65     # Moderate cohesion
        self.world_manager.current_state.political_stability = 55 # Moderate stability
        self.world_manager.current_state.mayor_approval = 45     # Unpopular mayor
        self.world_manager.current_state.town_budget = 80000     # Tight budget
        
        print("World initialized with:")
        print(f"- {len(self.character_system.characters)} characters")
        print(f"- {len(self.module_engine.module_definitions)} module definitions")
        print(f"- World state loaded from: {self.world_manager.config_path}")
        print(f"- Characters loaded from: {self.character_system.config_path}")
        print(f"- Modules loaded from: {self.module_engine.modules_dir}")
    
    def step(self):
        # Increment turn
        self.world_manager.current_state.turn_number += 1
        current_turn = self.world_manager.current_state.turn_number
        
        # Check for new module activations
        activation_events = self.module_engine.check_activation_conditions()
        
        # Process active modules
        progression_events = self.module_engine.process_turn()
        
        # Store events for UI
        self.turn_events = activation_events + progression_events
        
        # Record all events in the event system
        for event in self.turn_events:
            narrative_event = NarrativeEvent(
                turn=current_turn,
                event_type=event.get('type', 'unknown'),
                module_id=event.get('module_id'),
                title=event.get('title', ''),
                description=event.get('description', ''),
                characters_involved=event.get('characters', []),
                world_changes=event.get('world_changes', {}),
                metadata={
                    'priority': event.get('priority', 0),
                    'node_id': event.get('node_id'),
                    'transition_reason': event.get('transition_reason')
                }
            )
            self.event_system.record_event(narrative_event)
        
        # Apply any world state changes or events
        world_changes = self._apply_turn_effects()
        
        # Record world state changes as events
        if world_changes:
            world_event = NarrativeEvent(
                turn=current_turn,
                event_type='world_change',
                title='Natural World Changes',
                description=f'Gradual changes to world conditions',
                world_changes=world_changes,
                metadata={'source': 'natural_cycles'}
            )
            self.event_system.record_event(world_event)
        
        print(f"\n=== TURN {current_turn} ===")
        self._print_turn_summary()
    
    def _apply_turn_effects(self):
        # More complex gradual changes over time
        state = self.world_manager.current_state
        changes = {}
        
        # Slower, more gradual changes for better pacing
        
        # Mayor approval slowly declines without positive events
        if not any(m.status == 'active' for m in self.module_engine.active_modules.values()):
            if state.turn_number % 2 == 0:  # Every other turn
                old_approval = state.mayor_approval
                state.mayor_approval = max(0, state.mayor_approval - 1)
                if state.mayor_approval != old_approval:
                    changes['mayor_approval'] = -1
        
        # Economy has gentle natural fluctuations
        if state.turn_number % 5 == 0:  # Every 5 turns instead of 3
            if state.economy_health > 70:
                old_economy = state.economy_health
                state.economy_health = max(0, state.economy_health - 1)
                if state.economy_health != old_economy:
                    changes['economy_health'] = -1
            elif state.economy_health < 50:
                old_economy = state.economy_health
                state.economy_health = min(100, state.economy_health + 1)
                if state.economy_health != old_economy:
                    changes['economy_health'] = 1
        
        # Social cohesion affected by political stability (slower)
        if state.turn_number % 3 == 0:
            if state.political_stability < 25:
                old_social = state.social_cohesion
                state.social_cohesion = max(0, state.social_cohesion - 1)
                if state.social_cohesion != old_social:
                    changes['social_cohesion'] = -1
            elif state.political_stability > 75:
                old_social = state.social_cohesion
                state.social_cohesion = min(100, state.social_cohesion + 1)
                if state.social_cohesion != old_social:
                    changes['social_cohesion'] = 1
        
        # Budget decreases more gradually
        if state.economy_health < 30 and state.turn_number % 2 == 0:
            old_budget = state.town_budget
            state.town_budget = max(0, state.town_budget - 3000)
            if state.town_budget != old_budget:
                changes['town_budget'] = -3000
        
        # Trigger election season periodically
        if state.turn_number % 12 == 0:  # Every 12 turns
            if not state.election_season:
                state.election_season = True
                changes['election_season'] = True
        
        # Gentler deterministic cyclical events
        if state.turn_number % 10 == 0:  # Economic cycle every 10 turns
            if state.economy_health > 75:
                old_economy = state.economy_health
                state.economy_health = max(0, state.economy_health - 5)
                if state.economy_health != old_economy:
                    changes['economy_health'] = changes.get('economy_health', 0) - 5
            elif state.economy_health < 45:
                old_economy = state.economy_health
                state.economy_health = min(100, state.economy_health + 3)
                if state.economy_health != old_economy:
                    changes['economy_health'] = changes.get('economy_health', 0) + 3
        
        if state.turn_number % 15 == 0:  # Social cycle every 15 turns
            if state.social_cohesion > 80:
                old_social = state.social_cohesion
                state.social_cohesion = max(0, state.social_cohesion - 4)
                if state.social_cohesion != old_social:
                    changes['social_cohesion'] = changes.get('social_cohesion', 0) - 4
            elif state.social_cohesion < 40:
                old_social = state.social_cohesion
                state.social_cohesion = min(100, state.social_cohesion + 3)
                if state.social_cohesion != old_social:
                    changes['social_cohesion'] = changes.get('social_cohesion', 0) + 3
        
        if state.turn_number % 18 == 0:  # Political cycle every 18 turns
            if state.political_stability > 80:
                old_political = state.political_stability
                state.political_stability = max(0, state.political_stability - 5)
                if state.political_stability != old_political:
                    changes['political_stability'] = -5
            elif state.political_stability < 35:
                old_political = state.political_stability
                state.political_stability = min(100, state.political_stability + 4)
                if state.political_stability != old_political:
                    changes['political_stability'] = 4
        
        return changes
    
    def _print_turn_summary(self):
        state = self.world_manager.current_state
        print(f"Economy: {state.economy_health}, Political: {state.political_stability}, Social: {state.social_cohesion}")
        print(f"Mayor Approval: {state.mayor_approval}, Public Interest: {state.public_interest}")
        
        active_modules = self.module_engine.get_active_modules_summary()
        if active_modules:
            print("Active Modules:")
            for module in active_modules:
                print(f"  - {module['name']}: {module['current_scene']}")
        else:
            print("No active modules")
    
    def save_state(self):
        self.world_manager.save_state()
        print("World state saved")
    
    def load_state(self):
        loaded_state = self.world_manager.load_latest_state()
        if loaded_state:
            print(f"Loaded state from turn {loaded_state.turn_number}")
        else:
            print("No saved state found")
    
    def get_narrative_timeline(self, start_turn: int = 0, end_turn: int = None):
        """Get complete narrative timeline"""
        return self.event_system.get_narrative_timeline(start_turn, end_turn)
    
    def get_character_story(self, character_name: str):
        """Get all events involving a specific character"""
        return self.event_system.get_character_involvement(character_name)
    
    def get_conspiracy_trail(self):
        """Get all events that contributed to conspiracy evidence"""
        return self.event_system.get_conspiracy_evidence_trail()
    
    def get_turn_events(self, turn: int):
        """Get all events from a specific turn"""
        return self.event_system.get_events_by_turn(turn)