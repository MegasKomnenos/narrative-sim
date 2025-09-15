import sqlite3
import json
import os
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict

@dataclass
class Character:
    id: int
    name: str
    role: str  # mayor, business_owner, teacher, etc.
    location: str
    traits: Dict[str, int]  # ambition, charisma, integrity, etc. (0-10)
    relationships: Dict[str, int]  # character_name: relationship_strength (-10 to 10)
    status: str = "active"
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Character':
        return cls(**data)

class CharacterSystem:
    def __init__(self, db_path: str = "characters.db", config_path: str = "data/characters/characters.json"):
        self.db_path = db_path
        self.config_path = config_path
        self.characters: Dict[int, Character] = {}
        self._init_database()
        self._load_characters_from_config()
        self._load_characters_from_db()
    
    def _init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS characters (
                id INTEGER PRIMARY KEY,
                name TEXT UNIQUE,
                role TEXT,
                location TEXT,
                traits TEXT,
                relationships TEXT,
                status TEXT DEFAULT 'active'
            )
        ''')
        conn.commit()
        conn.close()
    
    def add_character(self, character: Character):
        self.characters[character.id] = character
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO characters 
            (id, name, role, location, traits, relationships, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            character.id, character.name, character.role, character.location,
            json.dumps(character.traits), json.dumps(character.relationships),
            character.status
        ))
        conn.commit()
        conn.close()
    
    def _load_characters_from_config(self):
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                characters_data = json.load(f)
                for char_data in characters_data:
                    character = Character(
                        char_data['id'],
                        char_data['name'],
                        char_data['role'],
                        char_data['location'],
                        char_data['traits'],
                        char_data['relationships']
                    )
                    self.characters[character.id] = character
    
    def _load_characters_from_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM characters')
        rows = cursor.fetchall()
        conn.close()
        
        for row in rows:
            character = Character(
                id=row[0], name=row[1], role=row[2], location=row[3],
                traits=json.loads(row[4]), relationships=json.loads(row[5]),
                status=row[6]
            )
            self.characters[character.id] = character
    
    def find_characters_by_condition(self, condition: Dict[str, Any], count: int = 1) -> List[Character]:
        matches = []
        for character in self.characters.values():
            if self._matches_condition(character, condition):
                matches.append(character)
                if len(matches) >= count:
                    break
        return matches
    
    def find_character_by_name(self, name: str) -> Optional[Character]:
        for character in self.characters.values():
            if character.name == name:
                return character
        return None
    
    def _matches_condition(self, character: Character, condition: Dict[str, Any]) -> bool:
        for key, value in condition.items():
            if key == "role" and character.role != value:
                return False
            elif key == "location" and character.location != value:
                return False
            elif key in character.traits:
                trait_value = character.traits[key]
                if isinstance(value, dict):
                    for op, target in value.items():
                        if op == ">=" and not (trait_value >= target):
                            return False
                        elif op == "<=" and not (trait_value <= target):
                            return False
                        elif op == ">" and not (trait_value > target):
                            return False
                        elif op == "<" and not (trait_value < target):
                            return False
                else:
                    if trait_value != value:
                        return False
        return True