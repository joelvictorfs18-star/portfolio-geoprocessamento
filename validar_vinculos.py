"""Validação demonstrativa de vínculos cadastrais: dados fictícios."""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path


def ler_csv(path, campos):
    with Path(path).open(encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        faltantes = set(campos) - set(leitor.fieldnames or [])
        if faltantes:
            raise ValueError(f"{path}: campos ausentes: {', '.join(sorted(faltantes))}")
        return [{c: (linha.get(c) or "").strip() for c in campos} for linha in leitor]


def validar(unidades, edificacoes):
    lotes_por_edificacao = defaultdict(list)
    for ed in edificacoes:
        if ed["id_edificacao"]:
            lotes_por_edificacao[ed["id_edificacao"]].append(ed["id_lote"])
    contagem_unidades = Counter(u["id_unidade"] for u in unidades if u["id_unidade"])

    resultado = []
    for unidade in unidades:
        id_unidade, id_edificacao, id_lote = (
            unidade[c] for c in ("id_unidade", "id_edificacao", "id_lote")
        )
        motivos = []
        if not id_unidade:
            motivos.append("UNIDADE_SEM_ID")
        elif contagem_unidades[id_unidade] > 1:
            motivos.append("ID_UNIDADE_DUPLICADO")
        if not id_lote:
            motivos.append("LOTE_UNIDADE_AUSENTE")
        if not id_edificacao:
            motivos.append("VINCULO_AUSENTE")
        elif id_edificacao not in lotes_por_edificacao:
            motivos.append("EDIFICACAO_INEXISTENTE")
        else:
            lotes = lotes_por_edificacao[id_edificacao]
            if len(lotes) > 1:
                motivos.append("ID_EDIFICACAO_DUPLICADO")
            elif not lotes[0]:
                motivos.append("LOTE_EDIFICACAO_AUSENTE")
            elif id_lote and id_lote != lotes[0]:
                motivos.append("LOTE_DIVERGENTE")
        resultado.append({
            **unidade,
            "status": "PENDENTE" if motivos else "CONSISTENTE",
            "motivos": ";".join(motivos),
        })
    return resultado


def gerar_relatorio(unidades, edificacoes, saida):
    u = ler_csv(unidades, ("id_unidade", "id_edificacao", "id_lote"))
    e = ler_csv(edificacoes, ("id_edificacao", "id_lote"))
    linhas = validar(u, e)
    destino = Path(saida)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=(
            "id_unidade", "id_edificacao", "id_lote", "status", "motivos"
        ))
        escritor.writeheader()
        escritor.writerows(linhas)
    return Counter(linha["status"] for linha in linhas)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unidades", required=True)
    parser.add_argument("--edificacoes", required=True)
    parser.add_argument("--saida", required=True)
    args = parser.parse_args()
    contagem = gerar_relatorio(args.unidades, args.edificacoes, args.saida)
    print(f"Consistentes: {contagem['CONSISTENTE']} | Pendentes: {contagem['PENDENTE']}")
