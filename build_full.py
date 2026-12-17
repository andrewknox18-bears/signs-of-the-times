# Rebuilds full/index.html from index.html with every dropdown open. Run after editing index.html.
import re
s=open('index.html').read()
for c in ('deeper','adv','um-why','um-math'):
    s=s.replace(f'<details class="{c}">',f'<details class="{c}" open>')
s=s.replace('· <a href="full/">full analysis</a></span>','· <a href="../">shorter version</a></span>')
old=re.search(r'<p class="fullnote">This is the shorter version\..*?</p>',s,re.S).group(0)
s=s.replace(old,'<p class="fullnote">This is the full analysis: the same letter as the <a href="../">main page</a>, with every "Go deeper" section opened. It updates with the main page.</p>')
s=s.replace('"https://signs-of-the-times.goatcounter.com/count"','"https://signs-of-the-times.goatcounter.com/count"')
open('full/index.html','w').write(s)
print(s.count(' open>'), 'opened')
