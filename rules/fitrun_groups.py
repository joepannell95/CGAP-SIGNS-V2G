import collections
def groups(R):
    L=collections.defaultdict(set)
    for r in R.values():
        for x in (r[2],r[3]):
            if x: L[r[1]].add(x)
    G=lambda l:'mach' if 'USE PUSH STICK' in l else 'amenity' if 'NO LIFEGUARD ON DUTY' in l else 'room' if 'EQUIPMENT CAN START AUTOMATICALLY' in l and 'KNOCK BEFORE ENTERING' in l else 'chem' if 'SDS AVAILABLE HERE' in l else 'gear' if 'LONG PANTS REQUIRED' in l else ''
    return {p:G(l) for p,l in L.items()},L
