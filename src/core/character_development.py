#!/usr/bin/env python3
"""
Character Development System for Conspiracy Plot
Tracks how key characters evolve through the revelation process
"""

class CharacterArc:
    def __init__(self, name, initial_state, motivations):
        self.name = name
        self.initial_state = initial_state
        self.current_state = initial_state.copy()
        self.motivations = motivations
        self.key_moments = []
        self.relationships = {}
        
    def add_moment(self, turn, event, emotional_impact, choice_made=None):
        """Record a key character moment"""
        moment = {
            'turn': turn,
            'event': event,
            'emotional_impact': emotional_impact,
            'choice_made': choice_made,
            'state_before': self.current_state.copy()
        }
        
        # Update character state based on emotional impact
        if emotional_impact == 'guilt':
            self.current_state['integrity'] += 1
            self.current_state['stress'] += 2
        elif emotional_impact == 'fear':
            self.current_state['courage'] -= 1
            self.current_state['stress'] += 3
        elif emotional_impact == 'determination':
            self.current_state['courage'] += 2
            self.current_state['integrity'] += 1
        elif emotional_impact == 'betrayal':
            self.current_state['trust'] -= 3
            self.current_state['anger'] += 2
            
        moment['state_after'] = self.current_state.copy()
        self.key_moments.append(moment)
        
    def get_character_summary(self):
        """Get current character development summary"""
        return {
            'name': self.name,
            'initial_state': self.initial_state,
            'current_state': self.current_state,
            'growth': {k: self.current_state[k] - self.initial_state[k] 
                      for k in self.current_state.keys()},
            'key_moments': len(self.key_moments),
            'latest_moment': self.key_moments[-1] if self.key_moments else None
        }

class ConspiracyCharacterTracker:
    def __init__(self):
        self.character_arcs = {}
        self.initialize_key_characters()
        
    def initialize_key_characters(self):
        """Initialize the main conspiracy characters"""
        
        # Elena Vasquez - The Whistleblower
        self.character_arcs['Elena Vasquez'] = CharacterArc(
            'Elena Vasquez',
            {'integrity': 8, 'courage': 6, 'stress': 3, 'trust': 7, 'anger': 2},
            ['truth', 'justice', 'community_welfare']
        )
        
        # Sarah Chen - The Conflicted Insider
        self.character_arcs['Sarah Chen'] = CharacterArc(
            'Sarah Chen',
            {'integrity': 6, 'courage': 4, 'stress': 5, 'trust': 5, 'anger': 3, 'guilt': 7},
            ['family_security', 'business_success', 'personal_redemption']
        )
        
        # Judge William Hartwell - The Patriarch
        self.character_arcs['Judge William Hartwell'] = CharacterArc(
            'Judge William Hartwell',
            {'integrity': 3, 'courage': 8, 'stress': 4, 'trust': 2, 'anger': 6, 'pride': 9},
            ['family_legacy', 'power_maintenance', 'control']
        )
        
        # Frank Morrison - The Old Timer
        self.character_arcs['Frank Morrison'] = CharacterArc(
            'Frank Morrison',
            {'integrity': 8, 'courage': 7, 'stress': 6, 'trust': 4, 'anger': 8, 'wisdom': 9},
            ['historical_truth', 'justice_for_past', 'community_healing']
        )
        
    def record_character_moment(self, character_name, turn, event, impact, choice=None):
        """Record a significant moment for a character"""
        if character_name in self.character_arcs:
            self.character_arcs[character_name].add_moment(turn, event, impact, choice)
            
    def get_character_development_summary(self):
        """Get development summary for all tracked characters"""
        return {name: arc.get_character_summary() 
                for name, arc in self.character_arcs.items()}
                
    def get_narrative_tension(self):
        """Calculate current narrative tension based on character states"""
        total_stress = sum(arc.current_state.get('stress', 0) 
                          for arc in self.character_arcs.values())
        total_anger = sum(arc.current_state.get('anger', 0) 
                         for arc in self.character_arcs.values())
        total_guilt = sum(arc.current_state.get('guilt', 0) 
                         for arc in self.character_arcs.values())
        
        return {
            'stress_level': total_stress,
            'anger_level': total_anger,
            'guilt_level': total_guilt,
            'tension_score': (total_stress + total_anger + total_guilt) / len(self.character_arcs)
        }
        
    def predict_character_choices(self, character_name, situation):
        """Predict how a character might respond to a situation"""
        if character_name not in self.character_arcs:
            return None
            
        arc = self.character_arcs[character_name]
        state = arc.current_state
        
        # Simple prediction based on current character state
        if situation == 'confrontation':
            if state.get('courage', 5) > 7 and state.get('integrity', 5) > 6:
                return 'stands_firm'
            elif state.get('stress', 5) > 8:
                return 'breaks_down'
            else:
                return 'seeks_compromise'
                
        elif situation == 'revelation_opportunity':
            if state.get('guilt', 0) > 6 and state.get('integrity', 5) > 5:
                return 'tells_truth'
            elif state.get('fear', 0) > 7:
                return 'stays_silent'
            else:
                return 'partial_truth'
                
        return 'unpredictable'