# ARA 285 · Luto & Apoio

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="84" alt="logo">

**Um lugar calmo para guardar memórias, rituais e quem pode ajudar — sem diagnóstico, sem prazo, sem pressa.**

Agente local e privado da família ARA (Comunicação & Comunidades). Roda só na sua máquina, em `127.0.0.1:2850`, sem rede externa, sem conta e sem telemetria. Python, só biblioteca padrão.

> **Ressalva forte:** este agente organiza memórias e apoio prático; **não faz diagnóstico**, não avalia gravidade e **não substitui** profissional de saúde mental, médico, psicólogo ou serviço de emergência. Luto não tem prazo certo nem jeito único. Se houver risco imediato, ligue **192 (SAMU)** ou **190 (Polícia)**. Para escuta sigilosa no Brasil, o **CVV atende pelo 188**, 24 horas.

## O que faz

- **Linha de memórias** ordenada por data, com etiquetas.
- **Rede de apoio**: quem ajuda, como ajuda — contatos são mascarados na saída.
- **Rituais** de memória (chá, carta, caminhada) na frequência que fizer sentido.
- **Marcos** de 1 semana a 1 ano calculados da data da perda, para planejar datas sensíveis.
- **Sugestões de acolhimento** práticas e sem cobrança; fase apenas descritiva pelo tempo, nunca diagnóstico.
- Demo determinística offline com dados fictícios e data de referência fixa (2026-12-16).

## Demo conferida

```text
ARA 285 · Luto & Apoio — demo (dados fictícios, offline)
Memória de: Dona Aurora (fictícia) · 89 dias desde a perda (referência 2026-12-16)
Fase descritiva: primeiros meses: oscilações são comuns, sem prazo para “superar”
Totais: 3 memórias · 2 pessoas na rede · 2 rituais · 3 marcos pela frente
Linha de memórias:
  2019-05-12 · O bolo de laranja — Receita anotada no caderno azul.
  2022-07-03 · Viagem ao interior — Foto na estação, risada no trem.
  2025-01-20 · Conselho repetido — “Vai com calma, mas vai.”
Próximos marcos: 3 meses em 2026-12-17, 6 meses em 2027-03-17, 1 ano em 2027-09-18
Ressalva: Este agente organiza memórias e apoio prático; não faz diagnóstico, não substitui profissional de saúde mental, médico, psicólogo ou serviço de emergência. Luto não tem prazo certo nem jeito único. Se houver risco imediato para você ou outra pessoa, ligue 192 (SAMU) ou 190 (Polícia). Para escuta sigilosa no Brasil, o CVV atende pelo 188, 24 horas.
```

![print da interface](assets/print.png)

![gráfico](assets/grafico.svg)

## Como rodar

```bash
make demo        # demo offline
make serve       # http://127.0.0.1:2850
./bin/ara285 acolher exemplo/acolhimento.json
./bin/ara285 grafico assets/grafico.svg
make check       # testes + demo + exemplo + diff do gráfico
```

Entrada JSON: `nome_lembrado`, `data_perda`, `data_referencia`, `memorias[]` (titulo/data/texto/etiquetas), `rede_apoio[]` (nome/relacao/como_ajuda/contato) e `rituais[]` (nome/frequencia/descricao). Veja `exemplo/acolhimento.json`.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara285","porta":2850}`
- `GET /api/demo` → resultado da demo fictícia
- `POST /api/acolher` → corpo JSON como o exemplo; devolve memórias, rede, rituais, marcos e a ressalva

## Testes e privacidade

`make test` roda a suíte (núcleo, mascaramento, marcos, gráfico determinístico e servidor). Nada sai da máquina: sem CDN, sem chamadas externas; e-mails, telefones e segredos na entrada são mascarados em qualquer saída.

## Licença

MIT © 2026 allyxzs
