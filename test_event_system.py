#!/usr/bin/env python3
"""
Test the enhanced event system
"""
from src.simulation import NarrativeSimulation

def test_event_system():
    print("=== TESTING ENHANCED EVENT SYSTEM ===")
    
    # Clear any existing events for clean test
    sim = NarrativeSimulation()
    sim.event_system.clear_events()
    
    print("Running 10 turns to generate events...")
    
    # Run simulation for several turns
    for i in range(10):
        sim.step()
        
        # Show conspiracy evidence accumulation
        state = sim.world_manager.current_state
        if state.conspiracy_evidence > 25:
            print(f"🔍 Conspiracy Evidence: {state.conspiracy_evidence}/100")
    
    print("\n=== EVENT SYSTEM ANALYSIS ===")
    
    # Test 1: Get narrative timeline
    print("\n1. COMPLETE NARRATIVE TIMELINE:")
    timeline = sim.get_narrative_timeline()
    for event in timeline:
        print(f"Turn {event.turn}: [{event.event_type}] {event.title}")
        if event.characters_involved:
            print(f"   Characters: {', '.join(event.characters_involved)}")
        if event.world_changes:
            changes = [f"{k}: {v:+}" for k, v in event.world_changes.items()]
            print(f"   Changes: {', '.join(changes)}")
        print()
    
    # Test 2: Character involvement tracking
    print("\n2. CHARACTER STORY TRACKING:")
    key_characters = ['Elena Vasquez', 'Sarah Chen', 'Judge William Hartwell']
    for character in key_characters:
        events = sim.get_character_story(character)
        if events:
            print(f"\n{character}'s story ({len(events)} events):")
            for event in events:
                print(f"  Turn {event.turn}: {event.title}")
    
    # Test 3: Conspiracy evidence trail
    print("\n3. CONSPIRACY EVIDENCE TRAIL:")
    conspiracy_events = sim.get_conspiracy_trail()
    total_evidence = 0
    for event in conspiracy_events:
        evidence_gain = event.world_changes.get('conspiracy_evidence', 0)
        total_evidence += evidence_gain
        print(f"Turn {event.turn}: +{evidence_gain} evidence - {event.title}")
        print(f"   {event.description[:100]}...")
    
    print(f"\nTotal conspiracy evidence accumulated: {total_evidence}")
    
    # Test 4: Turn-specific events
    print("\n4. TURN-SPECIFIC EVENT ANALYSIS:")
    for turn in range(1, 11):
        events = sim.get_turn_events(turn)
        if events:
            print(f"Turn {turn}: {len(events)} events")
            for event in events:
                print(f"  - {event.title}")
    
    print("\n=== EVENT SYSTEM TEST COMPLETE ===")

if __name__ == "__main__":
    test_event_system()