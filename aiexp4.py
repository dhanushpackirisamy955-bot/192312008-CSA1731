from collections import deque
def water_jug():
    q=deque([0,0])
    visited=set()
    while q:
        x,y=q.popleft()
        if(x,y)in visited:
            continue
        visited.add((x,y))
        print(x,y)
        if x==2 or y==2:
            print("target reached")
            return
        a=min(x,3-y)
        b=min(y,4-x)
        q.extend([(4,y),(x,3),(0,y),(x,0),(x-a,y+a),(x+b,y-b)])
        water_jug()
