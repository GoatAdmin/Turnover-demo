"""Builds sharepoint/all-demos-paste.txt. Needs D23-Demo cloned beside this repository. Run from the repository root: python3 tools/build_all_demos.py"""
import json,re
R=lambda p:open(p).read()
def split(s):
    m=re.findall(r'<script>(.*?)</script>',s,re.S);assert len(m)==1
    h=re.sub(r'<script>.*?</script>','',s,flags=re.S);return h,m[0]
t=R('index.html').replace('<button class="go" id="rslide">','<button class="go" id="rslide" style="display:none">')
hide='<style>a[href="wheel-tire/"],a[href="../"]{display:none!important}</style></head>'
P=[('Turnover log',t)]+[(n,R(p).replace('</head>',hide,1)) for n,p in(('Wheel and tire tracker','../D23-Demo/wheel-tire/index.html'),('D23 accountability','../D23-Demo/index.html'))]
arr=[]
for n,s in P:
    h,c=split(s);assert '</script' not in c.lower() and '<!--' not in c
    c=re.sub(r'(?<![.\w])innerWidth','window.innerWidth',c)
    arr.append('{name:'+json.dumps(n)+',html:'+json.dumps(h,ensure_ascii=False).replace('<','\\u003c')+',run:function(window,document,localStorage,navigator,location,self,top,print,scrollTo,addEventListener){\n'+c+'\n}}')
out='''<!-- Three demos on one page: turnover log, wheel and tire tracker, D23 accountability. Made-up data only.
     Paste ALL of this file into the Modern Script Editor web part. To change the height, edit 950px below. -->
<style class="rrd-css">.rrd{border:1px solid #dccdcd;font:15px "Segoe UI",system-ui,Arial,sans-serif;background:#fff;color:#2b0a0a}.rrd .rrd-nav{display:flex;flex-wrap:wrap;gap:8px;padding:10px 12px;background:#2b0a0a}.rrd .rrd-nav button{font:inherit;font-weight:600;min-height:42px;padding:0 18px;border:1px solid #8d3c3c;border-radius:8px;background:#451010;color:#fff;cursor:pointer}.rrd .rrd-nav button[aria-pressed=true]{background:#f2c14e;border-color:#f2c14e;color:#2b0a0a}.rrd iframe{display:block;width:100%;height:950px;border:0}.rrd .rrd-msg{padding:20px;margin:0}</style>
<div class="rrd"><p class="rrd-msg"><b>Still editing? This message is normal.</b> The demos only run on the saved page. Save as draft, then open the page to view it. If you still see this message on the saved page, the site is not running the code.</p></div>
<script type="text/javascript">
(function(){var m=document.querySelectorAll('.rrd .rrd-msg');for(var i=0;i<m.length;i++)m[i].innerHTML='<b>Step 1 worked, step 2 did not.</b> This site runs scripts, but the main demo code did not start. It may have been cut off when pasted, or it hit an error.'})();
</script>
<script type="text/javascript">
(function(){
var demos=['''+',\n'.join(arr)+'''];
// SharePoint can move or redraw a web part after a save, which empties the frame. check() puts the demos back.
var css=document.querySelector('style.rrd-css');if(css&&!document.head.contains(css))document.head.appendChild(css);
var KEY='__rrd';if(window[KEY])clearInterval(window[KEY].timer);
var st=window[KEY]={tab:window[KEY]?window[KEY].tab:0,parent:null,idle:0};
function build(host){
  var nav=document.createElement('div'),box=document.createElement('div'),f,d,fails=0;nav.className='rrd-nav';
  function show(i){
    st.tab=i;Array.prototype.forEach.call(nav.children,function(b,k){b.setAttribute('aria-pressed',String(k===i))});
    box.innerHTML='';f=document.createElement('iframe');f.title=demos[i].name;box.appendChild(f);
    try{d=f.contentDocument;d.open();d.write(demos[i].html);d.close();var w=f.contentWindow;demos[i].run(w,d,window.localStorage,w.navigator,w.location,w,w,function(){w.focus();w.print()},function(x,y){w.scrollTo(x,y)},function(a,b,c){w.addEventListener(a,b,c)})}
    catch(e){f=null;var p=document.createElement('p');p.className='rrd-msg';p.textContent='This demo could not start: '+e.message;box.innerHTML='';box.appendChild(p)}
  }
  demos.forEach(function(x,i){var b=document.createElement('button');b.type='button';b.textContent=x.name;b.onclick=function(){fails=0;show(i)};nav.appendChild(b)});
  host.innerHTML='';host.appendChild(nav);host.appendChild(box);st.parent=host.parentNode;
  host.rrdCheck=function(){st.parent=host.parentNode;if(!f)return;var ok=false;try{ok=nav.parentNode===host&&f.contentDocument===d&&!!d.querySelector('h1')}catch(e){}if(!ok&&fails++<20){host.innerHTML='';host.appendChild(nav);host.appendChild(box);show(st.tab)}};
  show(st.tab);
}
function check(){
  var hosts=document.querySelectorAll('.rrd'),i;
  if(!hosts.length&&st.parent&&st.parent.isConnected&&!st.parent.children.length){var h=document.createElement('div');h.className='rrd';st.parent.appendChild(h);hosts=[h]}
  for(i=0;i<hosts.length;i++){if(hosts[i].rrdCheck)hosts[i].rrdCheck();else build(hosts[i])}
  st.idle=hosts.length?0:st.idle+1;if(st.idle>60)clearInterval(st.timer);
}
check();st.timer=setInterval(check,500);
})();
</script>
'''

asc=lambda x:re.sub(r'[^\x00-\x7f]',lambda m:''.join('\\u%04x'%u for u in __import__('struct').unpack('>%dH'%(len(m[0].encode('utf-16-be'))//2),m[0].encode('utf-16-be'))),x)
def emit(name,items,cls,file,first):
    o=out.replace(',\n'.join(arr),',\n'.join(items))
    o=o.replace(out[:out.index('Made-up data')],'<!-- '+first+' ',1)
    if cls!='rrd':
        o=re.sub(r"\.rrd(?![\w-])",'.'+cls,o).replace('<div class="rrd">','<div class="'+cls+'">').replace("h.className='rrd'","h.className='"+cls+"'").replace('rrd-css','css-'+cls).replace("KEY='__rrd'","KEY='__"+cls+"'").replace('host.innerHTML=\'\';host.appendChild(nav);','host.innerHTML=\'\';nav.hidden=true;host.appendChild(nav);').replace('</style>\n<div class="'+cls,'.'+cls+' .rrd-nav[hidden]{display:none}</style>\n<div class="'+cls,1)
    i=o.index('<script');o=o[:i]+asc(o[i:])+'<!-- END OF FILE -->\n'
    assert o.isascii(),file
    open(file,'w').write(o);print(file,len(o))
emit('all',arr,'rrd','sharepoint/all-demos-paste.txt','Three demos on one page: turnover log, wheel and tire tracker, D23 accountability.')

