"""Build ../greywater-sigil.html: the whole game in one file that works offline."""
import os,re
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
s=open('index.html').read()
s=re.sub(r'<script src="(\w+\.js)[^"]*"></script>',lambda m:'<script>\n'+open(m[1]).read().replace('</script','<\\/script')+'\n</script>',s)
open('greywater-sigil.html','w').write(s); print(round(len(s)/1e6,2),'MB')
