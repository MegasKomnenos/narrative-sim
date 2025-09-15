import json
import sqlite3
import os
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from .world_state import WorldStateManager
from .character_system import CharacterSystem, Character

@dataclass
class ModuleInstance:
    id: str
    module_type: str
    current_node: str
    priority: int
    status: str  # active, completed, failed
    assigned_characters: Dict[str, List[int]]  # role -> character_ids
    state_data: Dict[str, Any]
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

class ModuleEngine:
    def __init__(self, world_manager: WorldStateManager, character_system: CharacterSystem, modules_dir: str = "data/modules"):
        self.world_manager = world_manager
        self.character_system = character_system
        self.modules_dir = modules_dir
        self.module_definitions: Dict[str, Dict] = {}
        self.active_modules: Dict[str, ModuleInstance] = {}
        self.db_path = "modules.db"
        self._init_database()
        self._load_all_modules()
    
    def _init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS module_instances (
                id TEXT PRIMARY KEY,
                module_type TEXT,
                current_node TEXT,
                priority INTEGER,
                status TEXT,
                assigned_characters TEXT,
                state_data TEXT
            )
        ''')
        conn.commit()
        conn.close()
    
    def _load_all_modules(self):
        if os.path.exists(self.modules_dir):
            for filename in os.listdir(self.modules_dir):
                if filename.endswith('.json'):
                    module_path = os.path.join(self.modules_dir, filename)
                    self.load_module_definition(module_path)
    
    def load_module_definition(self, module_path: str):
        with open(module_path, 'r') as f:
            module_def = json.load(f)
            self.module_definitions[module_def['id']] = module_def
    
    def check_activation_conditions(self):
        events = []
        for module_id, module_def in self.module_definitions.items():
            if module_id in self.active_modules:
                continue
            
            if self._should_activate_module(module_def):
                event = self._activate_module(module_def)
                if event:
                    events.append(event)
        return events
    
    def _should_activate_module(self, module_def: Dict) -> bool:
        activation_conditions = module_def.get('activation_conditions', {})
        world_state_conditions = activation_conditions.get('world_state', {})
        
        return self.world_manager.evaluate_condition(world_state_conditions)
    
    def _activate_module(self, module_def: Dict):
        module_id = module_def['id']
        
        # Recruit characters
        assigned_characters = {}
        character_names = []
        character_recruitment = module_def.get('character_recruitment', {})
        
        for role, recruitment_rule in character_recruitment.items():
            if 'name' in recruitment_rule:
                character = self.character_system.find_character_by_name(recruitment_rule['name'])
                if character and character.name not in character_names:
                    assigned_characters[role] = [character.id]
                    character_names.append(character.name)
            elif 'condition' in recruitment_rule:
                condition = recruitment_rule['condition']
                count = condition.pop('count', 1)
                characters = self.character_system.find_characters_by_condition(condition, count)
                assigned_characters[role] = [c.id for c in characters]
                for c in characters:
                    if c.name not in character_names:
                        character_names.append(c.name)
        
        # Create module instance
        instance = ModuleInstance(
            id=module_id,
            module_type=module_def['id'],
            current_node=module_def['narrative_graph']['start_node'],
            priority=module_def.get('priority', 5),
            status='active',
            assigned_characters=assigned_characters,
            state_data={}
        )
        
        self.active_modules[module_id] = instance
        print(f"Activated module: {module_def['name']}")
        
        # Return rich event data
        start_node = module_def['narrative_graph']['nodes'][module_def['narrative_graph']['start_node']]
        return {
            'type': 'module_activation',
            'module_id': module_id,
            'title': f"{module_def['name']} Begins",
            'description': start_node.get('description', 'A new story begins...'),
            'characters': character_names,
            'world_changes': start_node.get('world_changes', {}),
            'priority': module_def.get('priority', 5),
            'node_id': module_def['narrative_graph']['start_node']
        }
    
    def process_turn(self):
        events = []
        # Sort modules by priority (higher first)
        sorted_modules = sorted(
            self.active_modules.values(),
            key=lambda m: m.priority,
            reverse=True
        )
        
        for module in sorted_modules:
            if module.status == 'active':
                event = self._process_module(module)
                if event:
                    events.append(event)
        return events
    
    def _process_module(self, module: ModuleInstance):
        module_def = self.module_definitions[module.module_type]
        current_node_def = module_def['narrative_graph']['nodes'][module.current_node]
        
        # Apply world changes from current node
        world_changes = current_node_def.get('world_changes', {})
        if world_changes:
            self.world_manager.update_state(world_changes)
        
        # Check for transitions
        transitions = current_node_def.get('transitions', {})
        
        # If no transitions, this is a terminal node - mark as completed
        if not transitions:
            module.status = 'completed'
            print(f"Module {module.id} completed at terminal node {module.current_node}")
            
            return {
                'type': 'module_completion',
                'module_id': module.id,
                'title': f"{module_def['name']} Concluded",
                'description': current_node_def.get('description', 'The story reaches its conclusion.'),
                'characters': self._get_character_names_list(module.assigned_characters),
                'world_changes': world_changes,
                'priority': module.priority,
                'node_id': module.current_node
            }
        
        # Check for valid transitions
        for next_node, transition_def in transitions.items():
            condition = transition_def.get('condition', {})
            if self.world_manager.evaluate_condition(condition):
                old_node = module.current_node
                module.current_node = next_node
                print(f"Module {module.id} transitioned to {next_node}")
                
                # Get new scene description
                new_node_def = module_def['narrative_graph']['nodes'][next_node]
                
                return {
                    'type': 'module_progression',
                    'module_id': module.id,
                    'title': f"{module_def['name']} Develops",
                    'description': new_node_def.get('description', 'The story continues...'),
                    'characters': self._get_character_names_list(module.assigned_characters),
                    'world_changes': new_node_def.get('world_changes', {}),
                    'priority': module.priority,
                    'node_id': next_node,
                    'transition_reason': f"Transitioned from {old_node} due to world conditions"
                }
        
        return None  # No valid transitions found
    
    def get_active_modules_summary(self) -> List[Dict[str, Any]]:
        summary = []
        for module in self.active_modules.values():
            if module.status == 'active':
                module_def = self.module_definitions[module.module_type]
                current_node_def = module_def['narrative_graph']['nodes'][module.current_node]
                
                summary.append({
                    'name': module_def['name'],
                    'current_scene': current_node_def.get('description', 'Unknown'),
                    'characters': self._get_character_names(module.assigned_characters)
                })
        return summary
    
    def _get_character_names(self, assigned_characters: Dict[str, List[int]]) -> Dict[str, List[str]]:
        result = {}
        for role, char_ids in assigned_characters.items():
            names = []
            for char_id in char_ids:
                if char_id in self.character_system.characters:
                    names.append(self.character_system.characters[char_id].name)
            result[role] = names
        return result
    
    def _get_character_names_list(self, assigned_characters: Dict[str, List[int]]) -> List[str]:
        """Get flat list of all character names involved in module"""
        names = []
        for role, char_ids in assigned_characters.items():
            for char_id in char_ids:
                if char_id in self.character_system.characters:
                    name = self.character_system.characters[char_id].name
                    if name not in names:
                        names.append(name)
        return names