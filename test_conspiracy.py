#!/usr/bin/env python3

from src.simulation import NarrativeSimulation

def test_conspiracy_emergence():
    sim = NarrativeSimulation()
    
    print("=== TESTING CONSPIRACY EMERGENCE ===")
    print("Starting with lower stability to encourage conflict paths...")
    
    for i in range(25):
        sim.step()
        state = sim.world_manager.current_state
        
        # Print conspiracy evidence when it appears
        if state.conspiracy_evidence > 0:
            print(f"🔍 CONSPIRACY EVIDENCE: {state.conspiracy_evidence}/100")
        
        # Check for revelation activation
        if state.revelation_active:
            print(f"🚨 THE GREAT REVELATION ACTIVATED! Turn {state.turn_number}")
            break
        
        # Print key state changes
        if state.conspiracy_evidence > 50:
            print(f"📈 High conspiracy evidence detected: {state.conspiracy_evidence}")
        
        # Stop if we reach the revelation
        if 'the_great_revelation' in sim.module_engine.active_modules:
            print("🎭 Central crisis module is now active!")
            break

if __name__ == "__main__":
    test_conspiracy_emergence()