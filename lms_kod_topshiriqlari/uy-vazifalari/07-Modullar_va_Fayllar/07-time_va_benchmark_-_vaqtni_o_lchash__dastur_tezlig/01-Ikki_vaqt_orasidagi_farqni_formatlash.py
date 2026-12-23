from datetime import datetime, timezone

t1 = int(input())
t2 = int(input())

dt1 = datetime.fromtimestamp(t1, tz=timezone.utc)
dt2 = datetime.fromtimestamp(t2, tz=timezone.utc)

print(dt1.strftime("%Y-%m-%d %H:%M:%S"))
print(dt2.strftime("%Y-%m-%d %H:%M:%S"))

diff = abs(t2 - t1)
days = diff // 86400
rem = diff % 86400
hours = rem // 3600
minutes = (rem % 3600) // 60
seconds = rem % 60 

print(f"{days}d {hours:02d}:{minutes:02d}:{seconds:02d}")