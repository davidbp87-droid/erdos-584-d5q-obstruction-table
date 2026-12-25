import collections, itertools
def graph(q):
    def idx(side,t):
        v=0
        for x in t: v=v*q+x
        return side*q**5+v
    adj=[set() for _ in range(2*q**5)]
    for p in itertools.product(range(q),repeat=5):
        p0,p1,p3,p4,p5=p
        for l0 in range(q):
            l1=(p1+p0*l0)%q; l3=(p3+p0*l1)%q; l4=(p4+l0*p1)%q; l5=(p5+l0*p3)%q
            a=idx(0,p); b=idx(1,(l0,l1,l3,l4,l5)); adj[a].add(b); adj[b].add(a)
    return adj
def shortest_le8(adj):
    n=len(adj); best=999
    for s in range(n):
        dist={s:0}; parent={s:-1}; dq=collections.deque([s])
        while dq:
            u=dq.popleft()
            if dist[u]>=4: continue
            for v in adj[u]:
                if v not in dist: dist[v]=dist[u]+1; parent[v]=u; dq.append(v)
                elif v!=parent[u] and u!=parent[v]: best=min(best,dist[u]+dist[v]+1)
        if best<=8: return best
    return best
for q in (2,3,5):
    adj=graph(q); n=len(adj); e=sum(len(a) for a in adj)//2
    assert n==2*q**5 and e==q**6 and all(len(a)==q for a in adj)
    assert shortest_le8(adj)>8, q
    print(q,n,e,'no cycle <=8','delta2n2',q*q/4)
# negative control: chord between distance-3 vertices in D(5,3)
adj=graph(3); dist={0:0}; dq=collections.deque([0])
while dq:
    u=dq.popleft()
    for v in adj[u]:
        if v not in dist: dist[v]=dist[u]+1; dq.append(v)
w=[v for v,d in dist.items() if d==3][0]
adj[0].add(w); adj[w].add(0)
assert shortest_le8(adj)<=4, 'chord mutation not detected'
print('PASS 584: D(5,q) q=2,3,5 no cycle <=8; chord negative control detected')
