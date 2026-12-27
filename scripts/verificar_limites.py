"""Quality gate de performance: lê o statistics.json do relatório do JMeter e falha se passar dos limites.

Uso: python scripts/verificar_limites.py <perfil> [pasta-do-relatorio]
Ex.: python scripts/verificar_limites.py smoke relatorio
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    perfil = sys.argv[1]
    pasta = Path(sys.argv[2]) if len(sys.argv) > 2 else RAIZ / "relatorio"

    limites = json.loads((RAIZ / "limites.json").read_text(encoding="utf-8"))
    if perfil not in limites:
        print(f"Perfil desconhecido: {perfil}. Opções: {', '.join(limites)}")
        return 2
    limite = limites[perfil]

    estatisticas = json.loads((pasta / "statistics.json").read_text(encoding="utf-8"))
    total = estatisticas.pop("Total")

    linhas = [
        f"## Performance · perfil `{perfil}`",
        "",
        "| Requisição | Amostras | Erros (%) | Média (ms) | p95 (ms) | p99 (ms) | Vazão (req/s) |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for nome, s in sorted(estatisticas.items()):
        linhas.append(
            f"| {nome} | {s['sampleCount']} | {s['errorPct']:.2f} | {s['meanResTime']:.0f} | "
            f"{s['pct2ResTime']:.0f} | {s['pct3ResTime']:.0f} | {s['throughput']:.2f} |"
        )
    linhas.append(
        f"| **Total** | **{total['sampleCount']}** | **{total['errorPct']:.2f}** | **{total['meanResTime']:.0f}** | "
        f"**{total['pct2ResTime']:.0f}** | **{total['pct3ResTime']:.0f}** | **{total['throughput']:.2f}** |"
    )

    falhas = []
    if total["errorPct"] > limite["erro_max_pct"]:
        falhas.append(f"taxa de erro {total['errorPct']:.2f}% acima do limite de {limite['erro_max_pct']}%")
    if total["pct2ResTime"] > limite["p95_max_ms"]:
        falhas.append(f"p95 de {total['pct2ResTime']:.0f} ms acima do limite de {limite['p95_max_ms']} ms")

    linhas += ["", f"**Limites:** erro ≤ {limite['erro_max_pct']}% · p95 ≤ {limite['p95_max_ms']} ms", ""]
    linhas.append("❌ **Reprovado:** " + "; ".join(falhas) if falhas else "✅ **Aprovado** dentro dos limites.")
    resumo = "\n".join(linhas)
    print(resumo)

    destino = os.environ.get("GITHUB_STEP_SUMMARY")
    if destino:
        with open(destino, "a", encoding="utf-8") as f:
            f.write(resumo + "\n")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
