"""Draw 12 records per world, at random with a fixed seed, from those marked correct after checking the main claim only."""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coverage as c
SEED = 20261225
for w in ['alx', 'cappadocian', 'desert', 'syr']:
    pool = sorted(r for r in c.rows if c.rows[r]['world'] == w and c.st.get(r) == 'correct')
    print(w, len(pool), ' '.join(x.split('.', 1)[1] for x in sorted(random.Random(f'{SEED}-{w}').sample(pool, 12))))
