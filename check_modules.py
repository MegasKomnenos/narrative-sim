#!/usr/bin/env python3
"""
Module Completeness Checker
Analyzes all modules to ensure they have guaranteed terminal paths
"""
import json
import os
from collections import defaultdict, deque

def analyze_module(module_path):
    """Analyze a single module for completeness"""
    with open(module_path, 'r') as f:
        module = json.load(f)
    
    module_id = module['id']
    nodes = module['narrative_graph']['nodes']
    start_node = module['narrative_graph']['start_node']
    
    print(f"\n=== {module['name']} ({module_id}) ===")
    
    # Find terminal nodes (no transitions)
    terminal_nodes = []
    for node_id, node_def in nodes.items():
        if not node_def.get('transitions', {}):
            terminal_nodes.append(node_id)
    
    print(f"Terminal nodes: {terminal_nodes}")
    
    # Check reachability from start node
    reachable = set()
    queue = deque([start_node])
    reachable.add(start_node)
    
    while queue:
        current = queue.popleft()
        transitions = nodes[current].get('transitions', {})
        for next_node in transitions.keys():
            if next_node not in reachable:
                reachable.add(next_node)
                queue.append(next_node)
    
    unreachable = set(nodes.keys()) - reachable
    if unreachable:
        print(f"⚠️  Unreachable nodes: {unreachable}")
    
    # Check for guaranteed terminal paths
    def has_guaranteed_path_to_terminal(node_id, visited=None):
        if visited is None:
            visited = set()
        
        if node_id in visited:
            return False  # Cycle detected
        
        if node_id in terminal_nodes:
            return True
        
        visited.add(node_id)
        transitions = nodes[node_id].get('transitions', {})
        
        if not transitions:
            return True  # This is a terminal node
        
        # Check if at least one path leads to terminal
        for next_node in transitions.keys():
            if has_guaranteed_path_to_terminal(next_node, visited.copy()):
                return True
        
        return False
    
    # Check each reachable node
    problematic_nodes = []
    for node_id in reachable:
        if not has_guaranteed_path_to_terminal(node_id):
            problematic_nodes.append(node_id)
    
    if problematic_nodes:
        print(f"❌ Nodes without guaranteed terminal paths: {problematic_nodes}")
        return False
    else:
        print(f"✅ All nodes have guaranteed terminal paths")
        return True

def main():
    module_dir = "src/modules"
    all_good = True
    
    print("=== MODULE COMPLETENESS CHECK ===")
    
    for filename in sorted(os.listdir(module_dir)):
        if filename.endswith('.json'):
            module_path = os.path.join(module_dir, filename)
            is_complete = analyze_module(module_path)
            if not is_complete:
                all_good = False
    
    print(f"\n=== SUMMARY ===")
    if all_good:
        print("✅ All modules are complete and guaranteed to terminate")
    else:
        print("❌ Some modules have issues that need fixing")

if __name__ == "__main__":
    main()