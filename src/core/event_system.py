import sqlite3
import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime

@dataclass
class NarrativeEvent:
    id: Optional[int] = None
    turn: int = 0
    event_type: str = ""  # 'module_activation', 'module_progression', 'world_change', 'character_action'
    module_id: Optional[str] = None
    title: str = ""
    description: str = ""
    characters_involved: List[str] = None
    world_changes: Dict[str, Any] = None
    metadata: Dict[str, Any] = None
    timestamp: Optional[str] = None
    
    def __post_init__(self):
        if self.characters_involved is None:
            self.characters_involved = []
        if self.world_changes is None:
            self.world_changes = {}
        if self.metadata is None:
            self.metadata = {}
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()

class EventSystem:
    def __init__(self, db_path: str = "events.db"):
        self.db_path = db_path
        self._init_database()
    
    def _init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                turn INTEGER NOT NULL,
                event_type TEXT NOT NULL,
                module_id TEXT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                characters_involved TEXT,
                world_changes TEXT,
                metadata TEXT,
                timestamp TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_turn ON events(turn)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_module ON events(module_id)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_type ON events(event_type)')
        conn.commit()
        conn.close()
    
    def record_event(self, event: NarrativeEvent) -> int:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO events (turn, event_type, module_id, title, description, 
                              characters_involved, world_changes, metadata, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            event.turn,
            event.event_type,
            event.module_id,
            event.title,
            event.description,
            json.dumps(event.characters_involved),
            json.dumps(event.world_changes),
            json.dumps(event.metadata),
            event.timestamp
        ))
        event_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return event_id
    
    def get_events_by_turn(self, turn: int) -> List[NarrativeEvent]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM events WHERE turn = ? ORDER BY id', (turn,))
        rows = cursor.fetchall()
        conn.close()
        
        events = []
        for row in rows:
            event = NarrativeEvent(
                id=row[0], turn=row[1], event_type=row[2], module_id=row[3],
                title=row[4], description=row[5],
                characters_involved=json.loads(row[6]),
                world_changes=json.loads(row[7]),
                metadata=json.loads(row[8]),
                timestamp=row[9]
            )
            events.append(event)
        return events
    
    def get_events_by_module(self, module_id: str) -> List[NarrativeEvent]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM events WHERE module_id = ? ORDER BY turn', (module_id,))
        rows = cursor.fetchall()
        conn.close()
        
        events = []
        for row in rows:
            event = NarrativeEvent(
                id=row[0], turn=row[1], event_type=row[2], module_id=row[3],
                title=row[4], description=row[5],
                characters_involved=json.loads(row[6]),
                world_changes=json.loads(row[7]),
                metadata=json.loads(row[8]),
                timestamp=row[9]
            )
            events.append(event)
        return events
    
    def get_narrative_timeline(self, start_turn: int = 0, end_turn: Optional[int] = None) -> List[NarrativeEvent]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if end_turn is None:
            cursor.execute('SELECT * FROM events WHERE turn >= ? ORDER BY turn, id', (start_turn,))
        else:
            cursor.execute('SELECT * FROM events WHERE turn >= ? AND turn <= ? ORDER BY turn, id', 
                         (start_turn, end_turn))
        
        rows = cursor.fetchall()
        conn.close()
        
        events = []
        for row in rows:
            event = NarrativeEvent(
                id=row[0], turn=row[1], event_type=row[2], module_id=row[3],
                title=row[4], description=row[5],
                characters_involved=json.loads(row[6]),
                world_changes=json.loads(row[7]),
                metadata=json.loads(row[8]),
                timestamp=row[9]
            )
            events.append(event)
        return events
    
    def get_character_involvement(self, character_name: str) -> List[NarrativeEvent]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM events WHERE characters_involved LIKE ? ORDER BY turn', 
                      (f'%"{character_name}"%',))
        rows = cursor.fetchall()
        conn.close()
        
        events = []
        for row in rows:
            characters_involved = json.loads(row[6])
            if character_name in characters_involved:
                event = NarrativeEvent(
                    id=row[0], turn=row[1], event_type=row[2], module_id=row[3],
                    title=row[4], description=row[5],
                    characters_involved=characters_involved,
                    world_changes=json.loads(row[7]),
                    metadata=json.loads(row[8]),
                    timestamp=row[9]
                )
                events.append(event)
        return events
    
    def get_conspiracy_evidence_trail(self) -> List[NarrativeEvent]:
        """Get all events that contributed to conspiracy evidence"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM events 
            WHERE world_changes LIKE '%conspiracy_evidence%' 
            ORDER BY turn
        ''')
        rows = cursor.fetchall()
        conn.close()
        
        events = []
        for row in rows:
            world_changes = json.loads(row[7])
            if 'conspiracy_evidence' in world_changes:
                event = NarrativeEvent(
                    id=row[0], turn=row[1], event_type=row[2], module_id=row[3],
                    title=row[4], description=row[5],
                    characters_involved=json.loads(row[6]),
                    world_changes=world_changes,
                    metadata=json.loads(row[8]),
                    timestamp=row[9]
                )
                events.append(event)
        return events
    
    def clear_events(self):
        """Clear all events - for testing only"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM events')
        conn.commit()
        conn.close()