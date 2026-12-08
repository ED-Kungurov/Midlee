import os, zipfile, json, re

# Load base recipes
with open('scratch/solve_collisions.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'solve_collisions.py', 'exec'))

print(f"Loaded {len(active_recipes)} active recipes")

# We want to propose new definitions for the 30 colliding files.
# Let's write helper to check candidates for each colliding recipe:

# Map of recipe_id -> proposed (pattern, key)
# Let's inspect all candidate patterns!

