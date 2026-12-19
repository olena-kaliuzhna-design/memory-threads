import base64,os,json
os.chdir(os.path.dirname(os.path.abspath(__file__)));s=open('index.html').read()
def uri(p):return 'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode()
assets={'bg':uri('bg.webp'),'tree':uri('tree.webp'),'bowl':uri('bowl.webp')}
for f in os.listdir('boxes'):assets['boxes/'+f[:-5]]=uri('boxes/'+f)
for f in os.listdir('mem'):assets['mem/'+f[:-5]]=uri('mem/'+f)
inj='const ASSET='+json.dumps(assets)+';\nconst A=p=>ASSET[p.replace(/\\.webp$/,"")]||p;\n'
a="const img=s=>{const i=new Image();i.src=s;return i};";assert s.count(a)==1
s=s.replace(a,inj+"const img=s=>{const i=new Image();i.src=A(s);return i};")
a="i.src=`mem/${n}.webp`;";assert s.count(a)==1;s=s.replace(a,"i.src=A(`mem/${n}.webp`);")
clar='''<script type="text/javascript">
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "zv08zh93x3");
</script>
</head>'''
s=s.replace('</head>',clar,1)
a="function reveal(id){queue.push(id);";assert s.count(a)==1
s=s.replace(a,"function reveal(id){try{window.clarity&&clarity('event','memory_'+id)}catch(e){}queue.push(id);")
a="  if(grab&&grab.g===g)grab=null;done();ui();";assert s.count(a)==1
s=s.replace(a,"  try{window.clarity&&clarity('event','cut')}catch(e){}\n"+a)
open('index-standalone.html','w').write(s);print(os.path.getsize('index-standalone.html'))
