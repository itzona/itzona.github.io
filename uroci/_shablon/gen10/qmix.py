import re
META=re.compile(r'^(И двете|Двете|Нито|Няма значение|Няма разлика|Всички)')
def mix(Q):
    """верният отговор – на различни места (детерминирано по текста на въпроса)"""
    out=[]
    for q in Q:
        q=list(q); o=list(q[1]); k=q[2]; n=len(o)
        h=sum(map(ord,q[0]))
        for d in range(n):
            t=(h+d)%n
            if t==k or not (META.match(o[t]) or META.match(o[k])): break
        else: t=k
        o[k],o[t]=o[t],o[k]; q[1]=o; q[2]=t; out.append(q)
    return out
