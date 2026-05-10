def validate(p):
    return sum(bool(p.get(k)) for k in ['title','price','images'])>=2