"""Report record ids that appear twice in a specs file (a later one would silently replace an earlier one)."""
import re,glob,collections,os
for p in sorted(glob.glob(os.path.dirname(__file__)+'/specs_*.py')):
    k=re.findall(r"^\s{0,2}'([a-z]+\.[a-z0-9.\-]+)'\s*:\s*\{",open(p).read(),re.M)
    print(os.path.basename(p),len(k),[a for a,n in collections.Counter(k).items() if n>1])
