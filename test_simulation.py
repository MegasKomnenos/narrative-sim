#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.simulation import NarrativeSimulation

def test_simulation():
    print("Testing Narrative World Simulation...")
    
    # Create simulation
    sim = NarrativeSimulation()
    
    print(f"\nInitial state:")
    print(f"Turn: {sim.world_manager.current_state.turn_number}")
    print(f"Characters loaded: {len(sim.character_system.characters)}")
    print(f"Modules loaded: {len(sim.module_engine.module_definitions)}")
    
    # Run a few turns
    for i in range(5):
        print(f"\n--- Running turn {i+1} ---")
        sim.step()
    
    print("\nTest completed successfully!")

if __name__ == "__main__":
    test_simulation()