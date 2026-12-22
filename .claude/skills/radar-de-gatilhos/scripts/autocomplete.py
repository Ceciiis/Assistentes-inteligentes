#!/usr/bin/env python3
"""Coleta sugestões do Autocomplete do Google para uma lista de termos.

O Autocomplete mostra o que o Google sugere ao digitar. NÃO é volume de busca:
"0 sugestões" indica busca rara ou inexistente nessa forma, não prova que ninguém busca.

Uso:
  python3 -I autocomplete.py termos.txt saida.json
  python3 -I autocomplete.py termos.txt saida.json --expandir --max 80

Requer que o host suggestqueries.google.com esteja liberado na rede.
Baixo volume, com pausa entre pedidos e sem repetir tentativas. Para após 3 falhas seguidas.
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

HOST = "https://suggestqueries.google.com/complete/search"
PREFIXOS = ["como", "quanto", "quando", "por que", "o que"]


def sugestoes(termo, hl, gl):
    qs = urllib.parse.urlencode({"client": "firefox", "hl": hl, "gl": gl, "q": termo})
    req = urllib.request.Request(f"{HOST}?{qs}", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        bruto = resp.read()
    try:
        texto = bruto.decode("utf-8")
    except UnicodeDecodeError:
        texto = bruto.decode("latin-1")
    dados = json.loads(texto)
    return dados[1] if len(dados) > 1 else []


def montar_consultas(termos, expandir, limite):
    consultas = list(termos)
    if expandir:
        for t in termos:
            for p in PREFIXOS:
                if not t.lower().startswith(p):
                    consultas.append(f"{p} {t}")
    vistos, unicas = set(), []
    for c in consultas:
        if c.lower() not in vistos:
            vistos.add(c.lower())
            unicas.append(c)
    if len(unicas) > limite:
        print(f"Aviso: {len(unicas)} consultas; usando as primeiras {limite}.", file=sys.stderr)
    return unicas[:limite]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("termos", help="arquivo de texto, um termo por linha")
    ap.add_argument("saida", help="arquivo JSON de saída")
    ap.add_argument("--hl", default="pt-BR", help="idioma (padrão pt-BR)")
    ap.add_argument("--gl", default="br", help="país (padrão br)")
    ap.add_argument("--expandir", action="store_true", help="testa também 'como', 'quanto', 'quando', 'por que', 'o que' + termo")
    ap.add_argument("--max", type=int, default=60, help="máximo de consultas (padrão 60)")
    ap.add_argument("--pausa", type=float, default=1.2, help="segundos entre pedidos")
    args = ap.parse_args()

    with open(args.termos, encoding="utf-8") as f:
        termos = [linha.strip() for linha in f if linha.strip()]

    resultado, falhas_seguidas = {}, 0
    for consulta in montar_consultas(termos, args.expandir, args.max):
        try:
            resultado[consulta] = {"ok": True, "sugestoes": sugestoes(consulta, args.hl, args.gl)}
            falhas_seguidas = 0
        except Exception as erro:  # sem nova tentativa
            resultado[consulta] = {"ok": False, "erro": str(erro)[:120], "sugestoes": []}
            falhas_seguidas += 1
            if falhas_seguidas >= 3:
                print("Parando após 3 falhas seguidas (rede bloqueada ou limite do Google).", file=sys.stderr)
                break
        time.sleep(args.pausa)

    with open(args.saida, "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=1)

    ok = sum(1 for v in resultado.values() if v["ok"])
    print(f"{ok}/{len(resultado)} consultas coletadas -> {args.saida}")
    for consulta, v in resultado.items():
        print(f"## {consulta} [{len(v['sugestoes'])}]")
        for s in v["sugestoes"][:10]:
            print(f"  - {s}")


if __name__ == "__main__":
    main()
