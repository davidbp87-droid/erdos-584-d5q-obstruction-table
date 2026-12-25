import collections, json
def graph(q):
    # point vars (p0,p1,p3,p4,p5), line vars (l0,l1,l3,l4,l5); adjacency choice l0 for point
    def idx(side,t):
        v=0
        for x in t: v=v*q+x
        return side*q**5+v
    adj=[[] for _ in range(2*q**5)]
    import itertools
    for p in itertools.product(range(q),repeat=5):
        p0,p1,p3,p4,p5=p
        for l0 in range(q):
            l1=(p1+p0*l0)%q
            l3=(p3+p0*l1)%q
            l4=(p4+l0*p1)%q
            l5=(p5+l0*p3)%q
            a=idx(0,p); b=idx(1,(l0,l1,l3,l4,l5))
            adj[a].append(b); adj[b].append(a)
    return adj
def girth(adj):
    n=len(adj); best=10**9
    for s in range(n):
        dist=[-1]*n; parent=[-1]*n; dist[s]=0; dq=collections.deque([s])
        while dq:
            u=dq.popleft()
            if dist[u]*2+1>=best: continue
            for v in adj[u]:
                if dist[v]==-1:
                    dist[v]=dist[u]+1; parent[v]=u; dq.append(v)
                elif v!=parent[u] and u!=parent[v]:
                    cyc=dist[u]+dist[v]+1
                    if cyc<best: best=cyc
        if best<=4: break
    return best
def components(adj):
    seen=[0]*len(adj); comps=[]
    for s in range(len(adj)):
        if seen[s]: continue
        dq=[s]; seen[s]=1; c=0
        while dq:
            u=dq.pop(); c+=1
            for v in adj[u]:
                if not seen[v]: seen[v]=1; dq.append(v)
        comps.append(c)
    return sorted(comps,reverse=True)
rows=[]
for q in [2,3,5,7]:
    adj=graph(q); n=len(adj); e=sum(len(a) for a in adj)//2
    degs=set(len(a) for a in adj)
    g=girth(adj) if q<=5 else None
    # q=7: check no cycle <=8 via BFS depth4 from each vertex counting collisions
    nocyc8=None
    if q==7:
        nocyc8=True
        for s in range(n):
            dist={s:0}; parent={s:-1}; dq=collections.deque([s])
            while dq and nocyc8:
                u=dq.popleft()
                if dist[u]>=4: continue
                for v in adj[u]:
                    if v not in dist:
                        dist[v]=dist[u]+1; parent[v]=u; dq.append(v)
                    elif v!=parent[u] and u!=parent[v] and dist[u]+dist[v]+1<=8:
                        nocyc8=False; break
            if not nocyc8: break
    row=dict(q=q,n=n,e=e,degrees=sorted(degs),components=components(adj),girth=g,no_cycle_le8=nocyc8,
             delta_num=e,delta_den=n*n,delta2_n2=q*q/4)
    rows.append(row); print(row,flush=True)
json.dump(rows,open('d584.json','w'),indent=1)
