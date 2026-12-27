<h1 align="center">⚡ Portfólio QA · Performance com JMeter</h1>

<p align="center">
  Testes de <b>smoke</b>, <b>carga</b> e <b>estresse</b> da API <a href="https://github.com/ServeRest/ServeRest">ServeRest</a> com Apache JMeter,<br/>
  <b>quality gate</b> que quebra o pipeline quando a API fica lenta e relatório HTML publicado no GitHub Pages.
</p>

<p align="center">
  <a href="https://jmeter.apache.org"><img src="https://img.shields.io/badge/JMeter_5.6-171717?style=for-the-badge&logo=apachejmeter&logoColor=FE6A00" /></a>
  <a href="https://dev.java"><img src="https://img.shields.io/badge/Java_21-171717?style=for-the-badge&logo=openjdk&logoColor=FE6A00" /></a>
  <a href="https://www.python.org"><img src="https://img.shields.io/badge/Python-171717?style=for-the-badge&logo=python&logoColor=FE6A00" /></a>
  <a href="https://github.com/features/actions"><img src="https://img.shields.io/badge/GitHub_Actions-171717?style=for-the-badge&logo=githubactions&logoColor=FE6A00" /></a>
  <a href="https://azure.microsoft.com/products/devops/pipelines"><img src="https://img.shields.io/badge/Azure_Pipelines-171717?style=for-the-badge&logo=azurepipelines&logoColor=FE6A00" /></a>
</p>

<p align="center">
  <a href="../../actions/workflows/performance.yml"><img src="../../actions/workflows/performance.yml/badge.svg" alt="Performance" /></a>
</p>

<p align="center">
  📊 <b><a href="https://raphaellimasouza.github.io/portfolio-qa-jmeter/">Ver o relatório HTML da última execução</a></b>
</p>

---

## 🎯 O que este projeto mostra

| Competência | Onde ver |
|---|---|
| **Fluxo realista** com autenticação, criação, consulta e exclusão | `testes/serverest.jmx` |
| **setUp e tearDown**: cria o administrador antes e remove depois | grupos "Preparação" e "Limpeza" |
| **Correlação** de token e IDs com JSON Extractor | `POST /login` → `Authorization` · `POST /produtos` → `_id` |
| **Massa dinâmica** (`__UUID`, `__Random`) e tempo de leitura aleatório | samplers e Uniform Random Timer |
| **Perfis parametrizados** sem duplicar o plano | `perfis/*.properties` + `-q` |
| **Quality gate**: erro e p95 acima do limite reprovam o pipeline | `limites.json` + `scripts/verificar_limites.py` |
| **Resumo no próprio pipeline** (tabela por requisição) | aba *Summary* do GitHub Actions |
| **Ambiente isolado**: a carga vai no ServeRest local, nunca no público | `npx serverest` no pipeline |

## 📈 Perfis

| Perfil | Usuários | Rampa | Duração | Limite de erro | Limite de p95 | Quando roda |
|---|---:|---:|---:|---:|---:|---|
| **smoke** | 2 | 5 s | 30 s | 0% | 800 ms | todo push e pull request |
| **carga** | 20 | 30 s | 2 min | 1% | 1500 ms | toda segunda, 06:00 |
| **estresse** | 60 | 60 s | 3 min | 5% | 3000 ms | sob demanda |

## 🔁 Fluxo de cada usuário virtual

```
GET /produtos → POST /login → GET /usuarios → POST /produtos → GET /produtos/{id} → DELETE /produtos/{id}
```

Cada requisição valida o status HTTP. O produto criado é sempre excluído no fim da iteração, então a massa não cresce durante o teste.

## ▶️ Como executar

Requisitos: **Java 17+**, **Node 18+** e o [JMeter 5.6](https://jmeter.apache.org/download_jmeter.cgi) no `PATH` (ou em `JMETER_HOME`).

```bash
npx serverest -p 3000                 # em outro terminal: API local
bash scripts/executar.sh smoke         # ou carga | estresse
```

O relatório HTML fica em `relatorio/index.html`. Para apontar para outro ambiente: `HOST=meu-ambiente PORTA=443 PROTOCOLO=https bash scripts/executar.sh carga`.

Para abrir o plano no JMeter: `jmeter -t testes/serverest.jmx`.

## 🧭 Decisões técnicas

- **Carga só em ambiente controlado:** teste de carga em serviço público gratuito vira ataque. O pipeline sobe a própria instância da API.
- **Percentil, não média:** o limite usa o **p95**. A média esconde os usuários que esperaram muito.
- **Smoke a cada push:** pega script quebrado e regressão grosseira em 30 segundos, sem esperar a carga semanal.
- **Um plano, vários perfis:** usuários, rampa e duração vêm de propriedades, então ninguém mantém três cópias do `.jmx`.
- **Modo não-GUI:** a interface do JMeter serve para criar o teste; executar com ela distorce o resultado.

---

<p align="center">
  Feito por <b>Raphael Lima de Souza</b> · QA Sênior & Tech Lead · <a href="https://www.linkedin.com/in/raphael-lima-souza/">LinkedIn</a>
</p>
