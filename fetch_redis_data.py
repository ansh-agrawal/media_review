from src.cache import r

key=f"media:11:reviews"
ans=r.lrange(key,0,-1)
print(ans)