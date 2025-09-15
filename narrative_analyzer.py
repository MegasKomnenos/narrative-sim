#!/usr/bin/env python3
"""
Narrative Analysis Tool - Demonstrates the power of the event system
"""
from src.simulation import NarrativeSimulation
from collections import defaultdict

class NarrativeAnalyzer:
    def __init__(self, simulation: NarrativeSimulation):
        self.sim = simulation
    
    def analyze_story_structure(self):
        """Analyze the overall narrative structure"""
        timeline = self.sim.get_narrative_timeline()
        
        print("=== NARRATIVE STRUCTURE ANALYSIS ===")
        
        # Event type distribution
        event_types = defaultdict(int)
        for event in timeline:
            event_types[event.event_type] += 1
        
        print(f"\nEvent Distribution:")
        for event_type, count in event_types.items():
            print(f"  {event_type}: {count} events")
        
        # Character involvement analysis
        character_involvement = defaultdict(int)
        for event in timeline:
            for character in event.characters_involved:
                character_involvement[character] += 1
        
        print(f"\nTop Character Involvement:")
        sorted_chars = sorted(character_involvement.items(), key=lambda x: x[1], reverse=True)
        for char, count in sorted_chars[:10]:
            print(f"  {char}: {count} events")
        
        # World impact analysis
        world_impacts = defaultdict(int)
        for event in timeline:
            for change_type in event.world_changes.keys():
                world_impacts[change_type] += 1
        
        print(f"\nWorld State Changes:")
        for change_type, count in world_impacts.items():
            print(f"  {change_type}: {count} times")
    
    def analyze_conspiracy_narrative(self):
        """Analyze the conspiracy storyline specifically"""
        conspiracy_events = self.sim.get_conspiracy_trail()
        
        print("\n=== CONSPIRACY NARRATIVE ANALYSIS ===")
        
        if not conspiracy_events:
            print("No conspiracy evidence found yet.")
            return
        
        total_evidence = 0
        evidence_sources = defaultdict(int)
        
        print(f"\nConspiracy Evidence Timeline:")
        for event in conspiracy_events:
            evidence = event.world_changes.get('conspiracy_evidence', 0)
            total_evidence += evidence
            evidence_sources[event.module_id] += evidence
            
            print(f"Turn {event.turn}: +{evidence} evidence ({total_evidence} total)")
            print(f"  Source: {event.title}")
            print(f"  Key insight: {event.description[:80]}...")
            if event.characters_involved:
                print(f"  Characters: {', '.join(event.characters_involved)}")
            print()
        
        print(f"Evidence Sources:")
        for source, evidence in evidence_sources.items():
            print(f"  {source}: {evidence} points")
        
        # Check if revelation is imminent
        current_evidence = self.sim.world_manager.current_state.conspiracy_evidence
        if current_evidence >= 100:
            print(f"\n🚨 CONSPIRACY REVELATION TRIGGERED! ({current_evidence}/100)")
        elif current_evidence >= 75:
            print(f"\n⚠️  Conspiracy revelation imminent ({current_evidence}/100)")
        else:
            print(f"\n🔍 Conspiracy evidence building ({current_evidence}/100)")
    
    def analyze_character_arcs(self, character_names: list):
        """Analyze character development arcs"""
        print(f"\n=== CHARACTER ARC ANALYSIS ===")
        
        for character_name in character_names:
            events = self.sim.get_character_story(character_name)
            if not events:
                print(f"\n{character_name}: No recorded events")
                continue
            
            print(f"\n{character_name}'s Story Arc ({len(events)} events):")
            
            # Track character's impact on world
            world_impact = defaultdict(int)
            modules_involved = set()
            
            for event in events:
                modules_involved.add(event.module_id)
                for change_type, value in event.world_changes.items():
                    world_impact[change_type] += value
            
            print(f"  Modules involved: {len(modules_involved)}")
            print(f"  World impact: {dict(world_impact)}")
            
            # Show key moments
            print(f"  Key moments:")
            for i, event in enumerate(events[:5]):  # Show first 5 events
                print(f"    Turn {event.turn}: {event.title}")
            
            if len(events) > 5:
                print(f"    ... and {len(events) - 5} more events")
    
    def generate_story_summary(self):
        """Generate a narrative summary of the simulation"""
        timeline = self.sim.get_narrative_timeline()
        state = self.sim.world_manager.current_state
        
        print(f"\n=== STORY SUMMARY ===")
        print(f"After {state.turn_number} turns, the town has experienced:")
        
        # Count major events
        activations = [e for e in timeline if e.event_type == 'module_activation']
        completions = [e for e in timeline if e.event_type == 'module_completion']
        
        print(f"  - {len(activations)} major storylines began")
        print(f"  - {len(completions)} storylines concluded")
        
        # Current state
        print(f"\nCurrent Situation:")
        print(f"  Economy: {state.economy_health}/100")
        print(f"  Political Stability: {state.political_stability}/100")
        print(f"  Social Cohesion: {state.social_cohesion}/100")
        print(f"  Mayor Approval: {state.mayor_approval}/100")
        print(f"  Conspiracy Evidence: {state.conspiracy_evidence}/100")
        
        # Active storylines
        active_modules = self.sim.module_engine.get_active_modules_summary()
        if active_modules:
            print(f"\nOngoing Stories:")
            for module in active_modules:
                print(f"  - {module['name']}: {module['current_scene'][:60]}...")

def main():
    # Run a simulation
    sim = NarrativeSimulation()
    sim.event_system.clear_events()
    
    print("Running simulation for analysis...")
    for i in range(15):
        sim.step()
    
    # Analyze the results
    analyzer = NarrativeAnalyzer(sim)
    analyzer.analyze_story_structure()
    analyzer.analyze_conspiracy_narrative()
    analyzer.analyze_character_arcs(['Sarah Chen', 'Elena Vasquez', 'Judge William Hartwell'])
    analyzer.generate_story_summary()

if __name__ == "__main__":
    main()