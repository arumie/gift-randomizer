
import random
import json

def load_participants(filename='participants.json'):
    """Load participants from a JSON file."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {filename} not found. Please create the file with participant data.")
        exit(1)
    except json.JSONDecodeError:
        print(f"Error: {filename} is not valid JSON.")
        exit(1)

def assign_gift_exchange(participants, max_attempts=10000):
    """
    Assign gift exchange ensuring no one gives to someone in their same group.
    Uses a derangement-like approach with group constraints.
    Returns list of (giver, receiver) tuples or None if impossible.
    """
    for attempt in range(max_attempts):
        # Create a random permutation of participants
        givers = participants.copy()
        receivers = participants.copy()
        random.shuffle(receivers)
        
        # Try to create valid assignments
        assignments = []
        success = True
        
        for i, giver in enumerate(givers):
            receiver = receivers[i]
            
            # Check if assignment is valid
            if receiver["group"] == giver["group"] or receiver["name"] == giver["name"]:
                # Try to find a swap with someone later in the list
                found_swap = False
                for j in range(i + 1, len(receivers)):
                    potential_receiver = receivers[j]
                    potential_giver = givers[j]
                    
                    # Check if we can swap receivers[i] and receivers[j]
                    if (potential_receiver["group"] != giver["group"] and 
                        potential_receiver["name"] != giver["name"] and
                        receiver["group"] != potential_giver["group"] and
                        receiver["name"] != potential_giver["name"]):
                        # Swap them
                        receivers[i], receivers[j] = receivers[j], receivers[i]
                        receiver = receivers[i]
                        found_swap = True
                        break
                
                if not found_swap:
                    success = False
                    break
            
            assignments.append((giver, receiver))
        
        if success:
            # Verify all constraints are met
            if verify_assignments(assignments):
                return assignments
    
    return None

def verify_assignments(assignments):
    """Verify that all assignments meet the constraints."""
    givers_set = set()
    receivers_set = set()
    
    for giver, receiver in assignments:
        # Check constraints
        if giver["group"] == receiver["group"]:
            return False
        if giver["name"] == receiver["name"]:
            return False
        
        givers_set.add(giver["name"])
        receivers_set.add(receiver["name"])
    
    # Everyone should give and receive exactly once
    if len(givers_set) != len(assignments) or len(receivers_set) != len(assignments):
        return False
    
    return True

def main():
    participants = load_participants()
    
    # Validate we have enough people
    if len(participants) < 2:
        print("Error: Need at least 2 participants")
        exit(1)
    
    # Check if assignment is possible
    groups = {}
    for p in participants:
        groups[p["group"]] = groups.get(p["group"], 0) + 1
    
    total = len(participants)
    
    # Each person in a group can only receive from people outside their group
    # So for each group of size N, we need at least N people outside that group
    for group, count in groups.items():
        others = total - count
        if count > others:
            print(f"Error: Group {group} has {count} people but only {others} people in other groups.")
            print(f"Each person needs to receive from someone outside their group.")
            print(f"Impossible to create valid assignments. Please rebalance groups.")
            exit(1)
    
    assignments = assign_gift_exchange(participants)
    
    if assignments is None:
        print("Error: Could not find valid gift assignment. Try adjusting group sizes.")
        exit(1)
    
    # Print results
    for giver, receiver in assignments:
        print('---------------')
        print(f"{giver['name']} giver til {receiver['name']}")
    
    print('---------------')
    
    # Verify everyone gives and receives exactly once
    givers = [a[0]['name'] for a in assignments]
    receivers = [a[1]['name'] for a in assignments]
    assert len(set(givers)) == len(participants), "Not everyone gives"
    assert len(set(receivers)) == len(participants), "Not everyone receives"
    print("✓ All assignments valid!")
    print(f"Givers: {givers}")
    print(f"Receivers: {receivers}")



if __name__ == "__main__":
    main()
