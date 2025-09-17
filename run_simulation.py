#!/usr/bin/env python3
"""
Run simulation for 20 turns and capture all events
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.simulation import NarrativeSimulation

def run_20_turns():
    simulation = NarrativeSimulation()
    
    print("Running 20-turn simulation...")
    for turn in range(1, 21):
        simulation.step()
    
    # Get all events
    events = simulation.get_narrative_timeline(0, 20)
    return events, simulation

if __name__ == "__main__":
    events, sim = run_20_turns()
    
    print(f"\nCaptured {len(events)} events over 20 turns")
    print("Events saved for novel generation")