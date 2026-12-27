#!/usr/bin/env bash
# Executa o plano do JMeter em modo não-GUI, gera o relatório HTML e aplica o quality gate.
#   bash scripts/executar.sh [smoke|carga|estresse]
# Variáveis opcionais: JMETER_HOME, HOST (padrão localhost), PORTA (padrão 3000), PROTOCOLO (padrão http)
set -euo pipefail

PERFIL="${1:-smoke}"
JMETER="jmeter"
[ -n "${JMETER_HOME:-}" ] && JMETER="$JMETER_HOME/bin/jmeter"

rm -rf resultados relatorio
mkdir -p resultados

echo "▶ Perfil: $PERFIL · alvo: ${HOST:-localhost}:${PORTA:-3000}"
"$JMETER" -n \
  -t testes/serverest.jmx \
  -q "perfis/${PERFIL}.properties" \
  -Jhost="${HOST:-localhost}" -Jporta="${PORTA:-3000}" -Jprotocolo="${PROTOCOLO:-http}" \
  -l resultados/resultado.jtl \
  -j resultados/jmeter.log \
  -e -o relatorio

python3 scripts/verificar_limites.py "$PERFIL" relatorio
