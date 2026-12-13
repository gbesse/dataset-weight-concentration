
import math

def run(data):
    values=data["weights"]
    if not isinstance(values,list) or len(values)>100000 or any(type(w) not in (int,float) or not 0<=w<=10**15 for w in values):
        raise ValueError("weights")
    if not values or max(values)==0:
        return dict(size=len(values),positive=0,effective_size=None,largest_share=None)
    scale=max(values)
    ratios=[w/scale for w in values]
    total=math.fsum(ratios)
    squares=math.fsum(r*r for r in ratios)
    return dict(size=len(values),positive=sum(w>0 for w in values),effective_size=total*total/squares,largest_share=1/total)
