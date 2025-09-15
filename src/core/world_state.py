import sqlite3
import json
import os
from typing import Dict, Any, Optional
from dataclasses import dataclass, asdict

@dataclass
class WorldState:
    turn_number: int = 0
    economy_health: int = 52  # 0-100
    political_stability: int = 58  # 0-100
    social_cohesion: int = 65  # 0-100
    mayor_approval: int = 48  # 0-100
    election_season: bool = False
    election_active: bool = False
    town_budget: int = 100000
    public_interest: int = 35  # 0-100
    # Central Crisis Tracking
    conspiracy_evidence: int = 40  # 0-100 (investigation already underway)
    revelation_active: bool = False
    truth_revealed: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'WorldState':
        return cls(**data)

class WorldStateManager:
    def __init__(self, db_path: str = "world_state.db", config_path: str = "data/world_state/initial_state.json"):
        self.db_path = db_path
        self.config_path = config_path
        self.current_state = self._load_initial_state()
        self._init_database()
    
    def _load_initial_state(self) -> WorldState:
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                config_data = json.load(f)
                return WorldState.from_dict(config_data)
        return WorldState()
    
    def _init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS world_state (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                turn_number INTEGER,
                state_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()
    
    def save_state(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO world_state (turn_number, state_data)
            VALUES (?, ?)
        ''', (self.current_state.turn_number, json.dumps(self.current_state.to_dict())))
        conn.commit()
        conn.close()
    
    def load_latest_state(self) -> Optional[WorldState]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT state_data FROM world_state 
            ORDER BY turn_number DESC LIMIT 1
        ''')
        result = cursor.fetchone()
        conn.close()
        
        if result:
            state_data = json.loads(result[0])
            self.current_state = WorldState.from_dict(state_data)
            return self.current_state
        return None
    
    def update_state(self, changes: Dict[str, Any]):
        for key, value in changes.items():
            if hasattr(self.current_state, key):
                current_value = getattr(self.current_state, key)
                if isinstance(current_value, (int, float)) and isinstance(value, (int, float)):
                    # Add to numeric values
                    new_value = current_value + value
                    # Clamp values between 0-100 for percentage fields
                    if key in ['economy_health', 'political_stability', 'social_cohesion', 'mayor_approval', 'public_interest', 'conspiracy_evidence']:
                        new_value = max(0, min(100, new_value))
                    setattr(self.current_state, key, new_value)
                else:
                    # Replace non-numeric values
                    setattr(self.current_state, key, value)
    
    def evaluate_condition(self, condition: Dict[str, Any]) -> bool:
        for key, value in condition.items():
            if not hasattr(self.current_state, key):
                return False
            
            current_value = getattr(self.current_state, key)
            
            if isinstance(value, dict):
                for op, target in value.items():
                    if op == "<" and not (current_value < target):
                        return False
                    elif op == "<=" and not (current_value <= target):
                        return False
                    elif op == ">" and not (current_value > target):
                        return False
                    elif op == ">=" and not (current_value >= target):
                        return False
                    elif op == "==" and not (current_value == target):
                        return False
            else:
                if current_value != value:
                    return False
        
        return True