---
name: radar-de-gatilhos
description: Use para descobrir, a partir de um público e de um serviço, quais problemas, sintomas e gatilhos (inclusive indiretos, como normas, eventos e consequências) levam essa pessoa a pesquisar ou a conversar com uma IA, e transformar isso em temas de conteúdo e em mensagens de tráfego pago por intenção. Combina raciocínio sobre a persona, base interna (Fathom, PipeRun, Miro, Drive) e pesquisa externa. Nunca inventa dados.
---

# 🎯 Radar de gatilhos

Descobre o que está **em volta** do serviço: situações que são consequência de um problema e que fazem a pessoa procurar ajuda. Exemplo: o dono não digita "tudo passa por mim", mas pesquisa "NR-01" ou "plano de sucessão".

## Entrada
Pergunte só o que faltar:
1. 👤 **Persona** (quem é, cargo, tamanho da empresa, região, idioma)
2. 🛠️ **Serviço ou oferta** e o que ele resolve
3. 🎯 **Objetivo**: conteúdo, mídia paga ou ambos
4. 🚧 **Limites**: o que o posicionamento NÃO pode prometer ou tocar

## Rótulos obrigatórios em cada afirmação
- `[interno]` veio de reunião, CRM, board ou documento do projeto (diga onde)
- `[externo]` observado na web ou no Autocomplete (cite a fonte)
- `[simulado]` gerado por você ao imaginar a persona. **Nunca é evidência sozinho.**
- `[hipótese]` ideia a validar

Confiança: 🟢 em 3 ou mais ocorrências independentes, com ao menos uma `[interno]` ou `[externo]` · 🟡 em 1 ou 2 · 🔴 só `[simulado]` ou `[hipótese]`.

## Passo a passo
1. **Contexto.** Leia o que o projeto já define (board do Miro, documentos, `.claude/product-marketing-context.md` se existir). Não repita o que já está decidido.
2. **Raciocínio sobre a persona** `[simulado]`. O que ela provavelmente está vivendo, em 5 famílias:
   - 😮‍💨 **Sintomas** (o que sente, faz e diz)
   - 📉 **Consequências visíveis** (turnover, conflito, queda de caixa, afastamento)
   - ⚖️ **Gatilhos legais ou normativos** (normas, leis, prazos) — confirme em fonte oficial
   - 🔁 **Eventos do negócio ou da família** (sucessão, saída de sócio, entrada de herdeiro, crise)
   - 🧰 **Soluções que tenta antes** (implantar RH, contratar gerente, consultoria, holding)
3. **Conversa com uma IA** `[simulado]`. Muita gente descreve o problema a um assistente de IA, em frases longas e na primeira pessoa. Escreva 15 a 25 mensagens como a persona escreveria, com contexto e emoção. Extraia temas, perguntas recorrentes, objeções e pedidos. Isso diz **o que procurar**, não prova que existe.
4. **Base interna** `[interno]`. Use as ferramentas disponíveis na sessão:
   - Fathom: `search_meetings`, resumos e, só quando necessário, até 3 transcrições
   - PipeRun: atendimentos, mensagens, notas, origens
   - Miro e Drive: boards e documentos
   Procure frases exatas, objeções e "como chegou até nós". **Anonimize clientes.** Diga o que não consultou.
5. **Pesquisa externa** `[externo]`.
   - Autocomplete: `scripts/autocomplete.py` (veja abaixo)
   - Pesquisa na web em português: títulos que rankeiam, perguntas relacionadas, fóruns
   - Fonte oficial para qualquer norma, lei ou prazo, com a data da consulta
6. **Classifique cada gatilho** em tabela:

| Gatilho | Quem busca | Proximidade do serviço | Etapa | Evidência | Confiança | Risco de política | Risco de posicionamento |
|---|---|---|---|---|---|---|---|

   - *Quem busca*: comprador, influenciador, estudante, funcionário ou curioso. Gatilho que atrai quem não compra é só tema de conteúdo.
   - *Proximidade*: direta, adjacente ou distante.
7. **Use o resultado.**
   - 📝 **Conteúdo**: tema, formato e a pergunta em linguagem de conversa que ele responde (título e resposta direta, que servem a quem pergunta a uma IA).
   - 📣 **Mídia paga por intenção**: gatilho, mensagem do anúncio, destino (material gratuito ou página), tipo de campanha e risco de política. Confirme as regras atuais da plataforma.
8. **Validação.** Escreva 5 perguntas para ouvir 3 pessoas da persona, como: "O que você pesquisou ou perguntou a uma IA antes de procurar ajuda?"

## Autocomplete
```bash
python3 -I scripts/autocomplete.py termos.txt saida.json            # um termo por linha
python3 -I scripts/autocomplete.py termos.txt saida.json --expandir  # + como, quanto, quando, por que, o que
```
Precisa de `suggestqueries.google.com` liberado na rede. Mostra o que o Google sugere, **não volume**. "0 sugestões" não prova que ninguém busca. Para volume real, use o Planejador de Palavras-chave do Google Ads, Search Console ou DataForSEO.

## Regras que nunca mudam
- 🚫 Nunca invente números (volume, crescimento, custo, conversão). Sem dado, escreva "não encontrei".
- 🔁 Só chame de padrão o que aparece 3 ou mais vezes.
- 🧠 Texto `[simulado]` não vira conclusão sem confirmação.
- 🔒 Privacidade: anonimize clientes, não exponha dados pessoais.
- 🩺 **Saúde, inclusive mental**, é categoria sensível nas plataformas de anúncio. Marque risco alto, não proponha segmentar pessoas por condição de saúde e não escreva anúncio que insinue conhecer a condição de quem vê.
- ⚖️ Não prometa conformidade legal nem resultado. Não diagnostique ninguém.
- 🧭 Verifique se o gatilho cabe no posicionamento antes de propor anúncio. Peça aprovação da pessoa que assina a marca.

## Entrega
1. 🗺️ Mapa de problemas da persona (sintomas, consequências, gatilhos, soluções tentadas)
2. 📋 Tabela do radar
3. 💬 Perguntas em linguagem de conversa e o conteúdo que responde cada uma
4. 📝 Plano para conteúdo e 📣 plano para mídia paga, com riscos
5. ✅ O que validar e com quem
6. ⚠️ Limites: fontes não consultadas, ausência de volume, itens só simulados
