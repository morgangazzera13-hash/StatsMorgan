# v38 : rotations recalées sur la place au service et en réception, et sur le serveur
src=open('/home/claude/patch37.py').read()
for a,b in (("'/home/claude/v37/","'/home/claude/v38/"),('"/home/claude/v37/"','"/home/claude/v38/"'),("stats-morgan-v37","stats-morgan-v38"),("app37.js","app38.js"),("rot37.js","rot38.js")):src=src.replace(a,b)
src=src.replace("rep('Version 36','Version 37')","rep('Version 36','Version 38')")
exec(src)
