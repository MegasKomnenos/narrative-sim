#!/usr/bin/env python3
"""
Deterministic Test - Verify simulation produces identical results
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.simulation import NarrativeSimulation

def test_deterministic_behavior():
    print("=== Testing Deterministic Behavior ===")
    
    # Run simulation twice with identical starting conditions
    results1 = run_simulation_steps(10)
    results2 = run_simulation_steps(10)
    
    # Compare results
    print(f"\nComparison Results:")
    print(f"Run 1 final state: {results1}")
    print(f"Run 2 final state: {results2}")
    print(f"Identical results: {results1 == results2}")
    
    if results1 == results2:
        print("✅ DETERMINISTIC: Same inputs produce identical outputs")
    else:
        print("❌ NON-DETERMINISTIC: Results differ between runs")

def run_simulation_steps(num_steps):
    """Run simulation for specified steps and return final state"""
    sim = NarrativeSimulation()
    
    for i in range(num_steps):
        sim.step()
    
    state = sim.world_manager.current_state
    return {
        'turn': state.turn_number,
        'economy': state.economy_health,
        'political': state.political_stability,
        'social': state.social_cohesion,
        'mayor_approval': state.mayor_approval,
        'budget': state.town_budget,
        'active_modules': len([m for m in sim.module_engine.active_modules.values() if m.status == 'active'])
    }

if __name__ == "__main__":
    test_deterministic_behavior()