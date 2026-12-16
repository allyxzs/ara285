import re
from datetime import date, timedelta

RESSALVA=("Este agente organiza memórias e apoio prático; não faz diagnóstico, não substitui "
"profissional de saúde mental, médico, psicólogo ou serviço de emergência. Luto não tem prazo "
"certo nem jeito único. Se houver risco imediato para você ou outra pessoa, ligue 192 (SAMU) ou "
"190 (Polícia). Para escuta sigilosa no Brasil, o CVV atende pelo 188, 24 horas.")

def mascarar(texto):
    s=str(texto or '')
    s=re.sub(r'[\w.+-]+@[\w-]+\.[\w.-]+','[e-mail mascarado]',s)
    s=re.sub(r'(?i)\b(senha|token|segredo|chave)\s*[:=]\s*\S+',r'\1=[mascarado]',s)
    s=re.sub(r'(\+?55[\s-]?)?(\(?\d{2}\)?[\s-]?)?9?\d{4}[- ]\d{4}','[telefone mascarado]',s)
    return s

def _data(v,campo):
    try: return date.fromisoformat(str(v))
    except Exception: raise ValueError(f'data inválida em {campo}: {v!r} (use AAAA-MM-DD)')

def analisar(dados):
    if not isinstance(dados,dict): raise ValueError('entrada deve ser um objeto JSON')
    ref=_data(dados.get('data_referencia','2026-12-16'),'data_referencia')
    perda=_data(dados['data_perda'],'data_perda') if dados.get('data_perda') else None
    memorias=[]
    for m in dados.get('memorias',[]):
        d=_data(m['data'],'memorias.data') if m.get('data') else None
        memorias.append({'titulo':mascarar(m.get('titulo','Memória')),'data':d.isoformat() if d else None,
          'texto':mascarar(m.get('texto','')),'etiquetas':[mascarar(e) for e in m.get('etiquetas',[])]})
    memorias.sort(key=lambda x:(x['data'] or '9999',x['titulo']))
    rede=[{'nome':mascarar(p.get('nome','Pessoa')),'relacao':mascarar(p.get('relacao','')),
           'como_ajuda':mascarar(p.get('como_ajuda','')),'contato':mascarar(p.get('contato',''))}
          for p in dados.get('rede_apoio',[])]
    rituais=[{'nome':mascarar(r.get('nome','Ritual')),'frequencia':mascarar(r.get('frequencia','quando fizer sentido')),
              'descricao':mascarar(r.get('descricao',''))} for r in dados.get('rituais',[])]
    dias=(ref-perda).days if perda else None
    marcos=[]
    if perda:
        for n,rotulo in [(7,'1 semana'),(30,'1 mês'),(90,'3 meses'),(180,'6 meses'),(365,'1 ano')]:
            d=perda+timedelta(days=n)
            marcos.append({'rotulo':rotulo,'data':d.isoformat(),'dias_a_partir_da_referencia':(d-ref).days,
                           'situacao':'passado' if d<ref else ('hoje' if d==ref else 'futuro')})
    if dias is None: fase='sem data de referência da perda'
    elif dias<30: fase='primeiras semanas: o prático e o descanso vêm primeiro'
    elif dias<180: fase='primeiros meses: oscilações são comuns, sem prazo para “superar”'
    else: fase='tempo mais longo: memória e vínculo podem mudar de forma, sem apagar'
    sugestoes=['Escolha uma memória por vez; pare quando cansar.',
      'Peça ajuda concreta a alguém da rede (companhia, comida, burocracia).',
      'Marque datas sensíveis com antecedência e planeje companhia, se quiser.',
      'Cuide do básico possível: sono, água, comida e ar livre, sem cobrança.']
    if not rede: sugestoes.append('Considere anotar uma pessoa ou serviço de confiança na rede de apoio.')
    if not rituais: sugestoes.append('Um ritual simples (vela, foto, carta, caminhada) pode dar lugar à memória.')
    return {'agente':'ara285','nome_lembrado':mascarar(dados.get('nome_lembrado','')),
      'data_referencia':ref.isoformat(),'data_perda':perda.isoformat() if perda else None,
      'dias_desde_a_perda':dias,'fase_descritiva':fase,'memorias':memorias,'rede_apoio':rede,
      'rituais':rituais,'marcos':marcos,'sugestoes_acolhimento':sugestoes,
      'totais':{'memorias':len(memorias),'pessoas_na_rede':len(rede),'rituais':len(rituais),
                'marcos_futuros':sum(1 for m in marcos if m['situacao']!='passado')},
      'ressalva':RESSALVA,'privacidade':'tudo local; contatos e segredos são mascarados na saída'}

def demo_dados():
    return {'nome_lembrado':'Dona Aurora (fictícia)','data_perda':'2026-09-18','data_referencia':'2026-12-16',
     'memorias':[
       {'titulo':'O bolo de laranja','data':'2019-05-12','texto':'Receita anotada no caderno azul.','etiquetas':['família','cozinha']},
       {'titulo':'Viagem ao interior','data':'2022-07-03','texto':'Foto na estação, risada no trem.','etiquetas':['viagem']},
       {'titulo':'Conselho repetido','data':'2025-01-20','texto':'“Vai com calma, mas vai.”','etiquetas':['palavras']}],
     'rede_apoio':[
       {'nome':'Marina (fictícia)','relacao':'irmã','como_ajuda':'companhia aos domingos','contato':'marina@exemplo.invalid'},
       {'nome':'Paulo (fictício)','relacao':'amigo','como_ajuda':'ajuda com burocracia','contato':'(11) 90000-0000'}],
     'rituais':[{'nome':'Chá das 17h','frequencia':'sextas','descricao':'Uma xícara, a foto e dez minutos de lembrança.'},
                {'nome':'Carta mensal','frequencia':'dia 18','descricao':'Escrever o que ficou por dizer.'}]}

def demo():
    r=analisar(demo_dados()); t=r['totais']
    linhas=['ARA 285 · Luto & Apoio — demo (dados fictícios, offline)',
      f"Memória de: {r['nome_lembrado']} · {r['dias_desde_a_perda']} dias desde a perda (referência {r['data_referencia']})",
      f"Fase descritiva: {r['fase_descritiva']}",
      f"Totais: {t['memorias']} memórias · {t['pessoas_na_rede']} pessoas na rede · {t['rituais']} rituais · {t['marcos_futuros']} marcos pela frente",
      'Linha de memórias:']
    linhas += [f"  {m['data']} · {m['titulo']} — {m['texto']}" for m in r['memorias']]
    linhas.append('Próximos marcos: '+', '.join(f"{m['rotulo']} em {m['data']}" for m in r['marcos'] if m['situacao']!='passado'))
    linhas.append('Ressalva: '+RESSALVA)
    return '\n'.join(linhas)+'\n'

def grafico_svg(resultado=None):
    r=resultado or analisar(demo_dados()); t=r['totais']
    itens=[('Memórias',t['memorias'],'#8fb4d9'),('Rede de apoio',t['pessoas_na_rede'],'#a8c3a0'),
           ('Rituais',t['rituais'],'#c9b8e8'),('Marcos futuros',t['marcos_futuros'],'#e8d5a8')]
    mx=max([v for _,v,_ in itens]+[1]); barras=''
    for i,(rot,v,cor) in enumerate(itens):
        y=110+i*72; larg=int(520*v/mx)
        barras+=(f'<text x="60" y="{y+24}" fill="#dbe6f2" font-size="20" font-family="sans-serif">{rot}</text>'
                 f'<rect x="260" y="{y}" width="{larg}" height="34" rx="17" fill="{cor}"/>'
                 f'<text x="{280+larg}" y="{y+24}" fill="#ffffff" font-size="20" font-family="sans-serif">{v}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="460" viewBox="0 0 900 460">'
      '<rect width="900" height="460" rx="28" fill="#0b111c"/>'
      '<text x="60" y="62" fill="#f2f6fb" font-size="30" font-family="sans-serif">ARA 285 · Luto &amp; Apoio</text>'
      '<text x="60" y="90" fill="#93a7bd" font-size="17" font-family="sans-serif">memória organizada, sem diagnóstico e sem prazo</text>'
      +barras+'</svg>\n')
