# Changelog

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o versionamento segue o [SemVer](https://semver.org/lang/pt-BR/).

## [1.0.0] - 2026-12-27

### Adicionado
- Plano JMeter com setUp, fluxo da loja (6 requisições com correlação de token e IDs) e tearDown.
- Perfis de smoke, carga e estresse em arquivos `.properties`.
- Quality gate por taxa de erro e p95 (`limites.json` + `scripts/verificar_limites.py`).
- Pipelines no GitHub Actions e no Azure DevOps, com o ServeRest rodando localmente.
- Relatório HTML do JMeter publicado no GitHub Pages.
