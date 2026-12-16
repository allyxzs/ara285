import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analisar, demo_dados, RESSALVA

PAGINA=r"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>ARA 285 · Luto &amp; Apoio</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:#e8eff7;background:radial-gradient(900px 500px at 15% -10%,#24344d,#070b12 60%)}
main{max-width:1080px;margin:auto;padding:28px}.pill{display:inline-block;padding:6px 14px;border:1px solid #41597a;border-radius:999px;color:#a9c6e4}
h1{font-size:52px;margin:14px 0 4px}.sub{color:#9db1c7;max-width:720px;line-height:1.55}
.grade{display:grid;grid-template-columns:1.5fr 1fr;gap:18px;margin-top:22px}@media(max-width:760px){.grade{grid-template-columns:1fr}}
.cartao{background:rgba(255,255,255,.055);border:1px solid rgba(168,195,224,.18);border-radius:24px;padding:22px;backdrop-filter:blur(10px)}
.numero{font-size:72px;font-weight:750;color:#bcd6f2;line-height:1}.rot{color:#93a7bd}
.mem{border-left:2px solid #58779f;padding:4px 0 14px 18px;position:relative}.mem:before{content:"";position:absolute;left:-7px;top:8px;width:12px;height:12px;border-radius:50%;background:#8fb4d9}
.mem b{font-size:18px}.mem span{color:#8fa6bd;font-size:13px}.mem p{color:#c4d3e3;margin:4px 0}
.aviso{border-color:#8a6d3b;background:rgba(232,213,168,.08);line-height:1.55}
textarea{width:100%;min-height:130px;background:#0b1420;color:#dbe6f2;border:1px solid #334a66;border-radius:16px;padding:12px}
button{background:#8fb4d9;color:#0b1420;border:0;border-radius:999px;padding:11px 20px;font-weight:700;cursor:pointer}
pre{white-space:pre-wrap;color:#c4d3e3}li{margin:8px 0;color:#d5e1ee}
</style></head><body><main>
<span class="pill">● local e privado · 127.0.0.1:2850</span>
<h1>Luto &amp; Apoio</h1><p class="sub">Um lugar calmo para guardar memórias, rituais e quem pode ajudar — sem diagnóstico, sem prazo, sem pressa.</p>
<div class="grade"><section class="cartao"><div class="numero" id="dias">—</div><p class="rot" id="fase"></p><h2>Linha de memórias</h2><div id="memorias"></div></section>
<aside><section class="cartao"><h2>Rede e rituais</h2><ul id="rede"></ul><h2>Marcos</h2><ul id="marcos"></ul></section>
<section class="cartao aviso" style="margin-top:18px"><b>Ressalva importante</b><p id="ressalva"></p></section></aside></div>
<section class="cartao" style="margin-top:18px"><h2>Organizar o seu acolhimento (JSON)</h2>
<textarea id="entrada"></textarea><p><button onclick="enviar()">Organizar localmente</button></p><pre id="saida"></pre></section>
</main><script>
async function carregar(){const r=await (await fetch('/api/demo')).json();
 document.getElementById('dias').textContent=r.dias_desde_a_perda+' dias';
 document.getElementById('fase').textContent=r.fase_descritiva+' · memória de '+r.nome_lembrado;
 document.getElementById('memorias').innerHTML=r.memorias.map(m=>`<div class="mem"><span>${m.data}</span><br><b>${m.titulo}</b><p>${m.texto}</p></div>`).join('');
 document.getElementById('rede').innerHTML=r.rede_apoio.map(p=>`<li><b>${p.nome}</b> — ${p.como_ajuda}</li>`).join('')+r.rituais.map(x=>`<li>🕯 ${x.nome} (${x.frequencia})</li>`).join('');
 document.getElementById('marcos').innerHTML=r.marcos.map(m=>`<li>${m.rotulo}: ${m.data} (${m.situacao})</li>`).join('');
 document.getElementById('ressalva').textContent=r.ressalva;}
async function enviar(){const resp=await fetch('/api/acolher',{method:'POST',headers:{'Content-Type':'application/json'},body:document.getElementById('entrada').value});
 document.getElementById('saida').textContent=JSON.stringify(await resp.json(),null,2);}
carregar();
</script></body></html>"""

def make_handler():
    class H(BaseHTTPRequestHandler):
        def log_message(self,*a): pass
        def _send(self,code,body,ctype='application/json; charset=utf-8'):
            b=body.encode() if isinstance(body,str) else body
            self.send_response(code); self.send_header('Content-Type',ctype); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
        def do_GET(self):
            if self.path=='/api/health': self._send(200,json.dumps({'ok':True,'agente':'ara285','porta':2850}))
            elif self.path=='/api/demo': self._send(200,json.dumps(analisar(demo_dados()),ensure_ascii=False))
            elif self.path in ('/','/index.html'): self._send(200,PAGINA,'text/html; charset=utf-8')
            else: self._send(404,json.dumps({'erro':'não encontrado'}))
        def do_POST(self):
            if self.path!='/api/acolher': return self._send(404,json.dumps({'erro':'não encontrado'}))
            try:
                dados=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))) or b'{}')
                self._send(200,json.dumps(analisar(dados),ensure_ascii=False))
            except Exception as e: self._send(400,json.dumps({'erro':str(e)},ensure_ascii=False))
    return H

def serve(port=2850):
    srv=ThreadingHTTPServer(('127.0.0.1',port),make_handler())
    print(f'ARA 285 em http://127.0.0.1:{port} (Ctrl+C para parar)')
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
