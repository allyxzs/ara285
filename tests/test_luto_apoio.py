import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','src'))
from http.server import ThreadingHTTPServer
from luto_apoio.core import analisar, demo, demo_dados, grafico_svg, mascarar
from luto_apoio.web import make_handler, PAGINA

class TestCore(unittest.TestCase):
    def test_demo_deterministica(self): self.assertEqual(demo(),demo()); self.assertIn('89 dias',demo())
    def test_totais_e_ordenacao(self):
        r=analisar(demo_dados()); self.assertEqual(r['totais']['memorias'],3)
        self.assertEqual(r['memorias'][0]['titulo'],'O bolo de laranja')
    def test_marcos(self):
        r=analisar(demo_dados()); futuros=[m for m in r['marcos'] if m['situacao']=='futuro']
        self.assertEqual(futuros[0]['rotulo'],'3 meses')
    def test_mascaramento(self):
        r=analisar(demo_dados()); s=json.dumps(r)
        self.assertNotIn('marina@exemplo.invalid',s); self.assertNotIn('90000-0000',s)
        self.assertNotIn('abc123',mascarar('token=abc123'))
    def test_ressalva_sem_diagnostico(self):
        r=analisar(demo_dados()); self.assertIn('não faz diagnóstico',r['ressalva']); self.assertIn('188',r['ressalva'])
    def test_data_invalida(self):
        with self.assertRaises(ValueError): analisar({'data_perda':'18/09/2026'})
    def test_grafico_deterministico(self): self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn('<svg',grafico_svg())
    def test_sem_rede_sugere(self):
        r=analisar({'data_referencia':'2026-12-16'}); self.assertTrue(any('rede de apoio' in s for s in r['sugestoes_acolhimento']))

class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv=ThreadingHTTPServer(('127.0.0.1',0),make_handler()); cls.porta=cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever,daemon=True).start()
    @classmethod
    def tearDownClass(cls): cls.srv.shutdown()
    def get(self,p):
        with urllib.request.urlopen(f'http://127.0.0.1:{self.porta}{p}') as r: return r.read().decode()
    def test_health(self): self.assertEqual(json.loads(self.get('/api/health')),{'ok':True,'agente':'ara285','porta':2850})
    def test_demo_api(self): self.assertEqual(json.loads(self.get('/api/demo'))['totais']['memorias'],3)
    def test_pagina(self): self.assertIn('Ressalva importante',self.get('/'))
    def test_post(self):
        req=urllib.request.Request(f'http://127.0.0.1:{self.porta}/api/acolher',
            data=json.dumps(demo_dados()).encode(),headers={'Content-Type':'application/json'})
        with urllib.request.urlopen(req) as r: self.assertEqual(json.loads(r.read())['dias_desde_a_perda'],89)

if __name__=='__main__': unittest.main()
