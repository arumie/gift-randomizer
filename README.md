# Gift Randomizer

A Python script to randomly assign gift exchanges between participants while respecting group constraints (e.g., people in the same group won't give gifts to each other).

## Setup

1. Create a `participants.json` file in the root directory with your participant data:

```json
[
    { "name": "Bob", "group": 1 },
    { "name": "Joe", "group": 1 },
    { "name": "Alice", "group": 2 }
]
```

**Note:** The `participants.json` file is not tracked by git (it's in `.gitignore`) to keep personal information private.

2. Run the script:

```bash
python main.py
```

## Participant File Format

Each participant should be a JSON object with:
- `name`: The person's name (string)
- `group`: A group identifier (number) - people in the same group won't be paired together

## How It Works

The script:
1. Loads participants from `participants.json`
2. Randomly shuffles the participants
3. Assigns each person a gift recipient, ensuring:
   - No one is in the same group as their recipient
   - No one gives a gift to themselves
   - Everyone gives and receives exactly one gift

## Example Output

```
---------------
Bob giver til Alice
---------------
Joe giver til Bob
---------------
Alice giver til Joe
```

