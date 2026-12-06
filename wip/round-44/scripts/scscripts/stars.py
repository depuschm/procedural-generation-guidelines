import re, sys, collections
src = open(sys.argv[1]).read()
start = src.index('STAR_DESC starmap_array[]')
end = src.index('MAX_X_UNIVERSE << 1', start)
body = src[start:end]
pat = re.compile(r'\{\{\s*(\d+),\s*(\d+)\},\s*MAKE_STAR\s*\((\w+),\s*(\w+),\s*-1\),\s*(\w+),\s*(\d+),\s*(\d+)\}')
stars = pat.findall(body)
print("stars", len(stars))
print(collections.Counter(s[2] for s in stars))
print(collections.Counter(s[3] for s in stars))
defined = [s for s in stars if s[4] != '0']
print("defined", len(defined))
print(collections.Counter(s[4] for s in defined))
xs=[int(s[0]) for s in stars]; ys=[int(s[1]) for s in stars]
print(min(xs),max(xs),min(ys),max(ys))
seeds = collections.Counter((s[0],s[1]) for s in stars)
print("dup coords", [k for k,v in seeds.items() if v>1])
