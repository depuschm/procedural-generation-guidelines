import re, sys, collections
src = open(sys.argv[1]).read()
start = src.index('const PlanetFrame planet_array')
body = src[start:]
ents = re.findall(r'\{ /\* (\w+) \*/\s*MAKE_BYTE \((\w+) \+ (\w+),\s*(\w+)\).*?\n\s*(\w+), /\* Tectonics.*?MAKE_BYTE \((\w+), (\w+)\).*?_XLAT_TAB,\s*(\d+), (\d+), (\d+), (\d+),', body, re.S)
print(len(ents))
for e in ents:
    print("%-24s %-18s %-15s %-12s %-16s %-14s %-8s faults=%s depth=%s blem=%s base=%s" % e)
print(collections.Counter((e[1],e[2]) for e in ents))
