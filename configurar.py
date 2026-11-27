"""Execute: python configurar.py https://seudominio.com.br 5544999999999"""
from pathlib import Path
from urllib.parse import urlsplit
import sys,re,json,html
from xml.sax.saxutils import escape
if len(sys.argv)!=3: raise SystemExit(__doc__)
base=sys.argv[1].rstrip('/'); phone=sys.argv[2]; u=urlsplit(base)
if u.scheme!='https' or not u.hostname or u.path or u.query or u.fragment or not re.fullmatch(r'55\d{10,11}',phone): raise SystemExit('Informe domínio HTTPS sem caminho e WhatsApp com 55 + DDD + número.')
root=Path(__file__).resolve().parent
(root/'assets/config.js').write_text('window.AD_CONFIG = '+json.dumps({'whatsapp':phone})+';\n')
urls=[]
for p in sorted(root.rglob('index.html')):
 rel=p.relative_to(root).parent.as_posix(); url=base+'/' + (rel+'/' if rel!='.' else '')
 text=p.read_text(encoding='utf8'); text=re.sub(r'<link rel="canonical"[^>]*>','',text);text=re.sub(r'<meta property="og:url"[^>]*>','',text)
 text=text.replace('</head>',f'<link rel="canonical" href="{html.escape(url,quote=True)}"><meta property="og:url" content="{html.escape(url,quote=True)}"></head>');p.write_text(text,encoding='utf8');urls.append(url)
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+escape(x)+'</loc></url>\n' for x in urls)+'</urlset>\n')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
print('Configurado:',len(urls),'páginas. Teste o WhatsApp antes de publicar.')
