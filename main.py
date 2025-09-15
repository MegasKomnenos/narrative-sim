#!/usr/bin/env python3
"""
Narrative World Simulation - Main Entry Point

A deterministic narrative simulation where story modules create emergent 
storytelling through character interactions and world state changes.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.simulation import NarrativeSimulation
from src.ui.main_interface import MainInterface

def main():
    print("=== Narrative World Simulation ===")
    print("Deterministic storytelling through emergent narrative modules")
    print()
    
    # Create simulation
    simulation = NarrativeSimulation()
    
    # Create and run GUI
    interface = MainInterface(simulation)
    interface.run()

if __name__ == "__main__":
    main()