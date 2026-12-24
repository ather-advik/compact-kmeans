"""Deterministic k-means with explicit empty-cluster handling."""
import math

def fit(points,k,max_iter=100,tol=1e-9):
    if not points or not isinstance(k,int) or not 1<=k<=len(points): raise ValueError("require 1 <= k <= number of points")
    d=len(points[0])
    if d==0 or any(len(p)!=d or any(not math.isfinite(x) for x in p) for p in points): raise ValueError("points must be finite vectors with equal positive dimension")
    if max_iter<1 or tol<0: raise ValueError("invalid iteration limit or tolerance")
    centers=[tuple(p) for p in points[:k]]
    labels=[]
    for _ in range(max_iter):
        labels=[min(range(k),key=lambda c:(sum((x-y)**2 for x,y in zip(p,centers[c])),c)) for p in points]
        groups=[[p for p,l in zip(points,labels) if l==c] for c in range(k)]
        new=[]
        for c,g in enumerate(groups):
            if g: new.append(tuple(sum(p[j] for p in g)/len(g) for j in range(d)))
            else: new.append(centers[c])
        shift=max(sum((x-y)**2 for x,y in zip(a,b)) for a,b in zip(centers,new))
        centers=new
        if shift<=tol*tol: break
    labels=[min(range(k),key=lambda c:(sum((x-y)**2 for x,y in zip(p,centers[c])),c)) for p in points]
    inertia=sum(sum((x-y)**2 for x,y in zip(p,centers[l])) for p,l in zip(points,labels))
    return centers,labels,inertia
