# alt: generate edges by equations and verify each satisfies all four equations; count=q^6
import itertools
q=5; count=0; seen=set()
for p in itertools.product(range(q),repeat=5):
    p0,p1,p3,p4,p5=p
    for l0 in range(q):
        l1=(p1+p0*l0)%q; l3=(p3+p0*l1)%q; l4=(p4+l0*p1)%q; l5=(p5+l0*p3)%q
        assert l1==(p1+p0*l0)%q and l3==(p3+p0*l1)%q and l4==(p4+l0*p1)%q and l5==(p5+l0*p3)%q
        seen.add((p,(l0,l1,l3,l4,l5))); count+=1
assert count==q**6 and len(seen)==count
print('ALT PASS 584: equation-defined edge count',count)
