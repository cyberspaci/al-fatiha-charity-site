from pathlib import Path
p=Path('index.html')
s=p.read_text()
old="d.addEventListener('click',function(e){if(e.target===d)d.close()})})()"
new="d.addEventListener('click',function(e){if(e.target===d)d.close()});document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('dialog.donation-dialog').forEach(function(x,i){if(i)x.remove()});document.querySelectorAll('.donate-trigger').forEach(function(x,i){if(i)x.remove()})},{once:true})})()"
n=s.count(old)
if n!=2: raise SystemExit(f'Expected 2 init scripts, found {n}')
p.write_text(s.replace(old,new))
