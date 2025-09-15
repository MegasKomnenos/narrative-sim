# Narrative World Simulation

A deterministic desktop application that simulates a living world where narrative-driven modules create emergent storytelling through character interactions and world state changes.

## 🎭 Features

- **100 Dynamic Characters**: Diverse population with traits, relationships, and roles
- **17+ Narrative Modules**: Complex branching storylines with 10-20+ nodes each
- **Deterministic Simulation**: Same starting conditions produce identical outcomes
- **Enhanced Event Tracking**: Clear turn-by-turn progression with visual indicators
- **Multi-tab Interface**: Overview, World State, Characters, and Events tabs
- **Proper Story Pacing**: Natural dramatic progression from peaceful to crisis

## 🚀 Quick Start

```bash
# Run the full simulation with GUI
python main.py

# Test deterministic behavior
python test_deterministic.py

# Console test run
python test_simulation.py
```

## 🎪 Current Narrative Modules

### **Community & Culture**
- Annual Cultural Festival
- High School Sports Championship  
- High School Reunion Drama
- Coffee Shop Business Rivalry

### **Politics & Governance**
- Mayoral Election Drama
- City Hall Corruption Scandal
- Controversial Development Project

### **Social Issues**
- Affordable Housing Crisis
- Youth Counter-Culture Movement
- Religious Freedom Dispute
- Generational Wealth Divide

### **Crisis Management**
- Public Health Emergency
- Local Economic Downturn
- Rising Crime Concerns
- Education System Crisis
- Infrastructure Failure
- Environmental Disaster

## 🏗️ Project Structure

```
narrative-world-sim/
├── main.py                    # Application entry point
├── src/
│   ├── core/                  # Core simulation systems
│   ├── modules/               # 17 narrative modules (JSON)
│   ├── ui/                    # Enhanced GUI interface
│   └── simulation.py          # Main coordinator
├── data/small_town/           # 100 character definitions
├── docs/                      # All documentation
└── tests/                     # Test files
```

## 🎯 How It Works

1. **Deterministic World**: Economy, politics, social conditions evolve through pre-orchestrated cycles
2. **100 Characters**: Townspeople with detailed traits participate in narrative modules
3. **Dynamic Modules**: JSON-defined story arcs activate based on world conditions
4. **Turn Processing**: Sequential module execution with priority-based conflict resolution
5. **Emergent Stories**: Multiple modules interact to create complex narratives
6. **Event Tracking**: Clear visual indicators show what's new each turn

## 📊 Example Narrative Flow

- **Turns 1-2**: Peaceful town establishment
- **Turn 3**: Coffee shop rivalry begins (gentle conflict)
- **Turn 4**: Community events activate (sports, reunion)
- **Turn 5+**: Crises emerge only if conditions deteriorate
- **Result**: Natural story progression with earned drama

## 🎮 Interface Features

- **Turn-by-Turn Tracking**: See exactly what changed each turn
- **Visual Event Indicators**: 📖 NEW, 🔄 PROGRESSION, ✅ COMPLETED
- **Highlighted Changes**: New modules appear in red bold text
- **Organized Display**: Clear sections for active modules, recent changes, world status
- **Complete History**: Events tab maintains full chronological log

## 📚 Documentation

See `/docs/` directory for comprehensive documentation:
- **PRD.md**: Complete product requirements
- **PROJECT_STRUCTURE.md**: Detailed architecture overview
- **PACING_IMPROVEMENTS.md**: Writer's perspective on narrative flow
- **UI_IMPROVEMENTS.md**: Interface enhancement details
- **EXPANSION_SUMMARY.md**: Development progress summary

## 🎯 Technical Achievements

✅ **Fully Deterministic** - No random elements, identical results guaranteed  
✅ **Complex Narratives** - Multi-stage branching storylines  
✅ **Dynamic Activation** - Modules trigger based on world conditions  
✅ **Scalable Architecture** - Ready for expansion to larger populations  
✅ **Enhanced UX** - Clear event tracking and visual progression  
✅ **Proper Pacing** - Natural dramatic flow from setup to climax

## 🎬 Perfect for

- **Narrative Design Research**: Study emergent storytelling patterns
- **Game Development**: Prototype dynamic story systems  
- **Simulation Enthusiasts**: Explore complex system interactions
- **Writers**: Understand multi-threaded narrative structures
- **Anyone**: Who enjoys watching stories unfold organically

**Experience the art of deterministic storytelling!** 🎭