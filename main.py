LINE = '12% left: I clocked out at your 2:13 AM doomscroll — the flashlight was overtime.'

print(LINE)
try:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w').write(LINE+'\n')
except OSError:
    pass
