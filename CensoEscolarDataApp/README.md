# CensoEscolarDataApp

Aplicação em Python que extrai as Instituições de Ensino (IE) da **Paraíba (PB)** dos
microdados do **Censo Escolar 2025** (INEP) e gera um arquivo JSON.

## Como usar
1. `pip install -r requirements.txt`
2. Baixe os microdados do Censo Escolar 2025 (INEP) e coloque em
   `dados/arquivos_do_censo/microdados_censo_escolar_2025_v2/dados/`
3. `python app.py`

O JSON é gerado em `dados/processados/instituicoes_ensino_pb_2025.json`. Se a pasta
`../CensoEscolarWeb` existir, o arquivo também é copiado para `../CensoEscolarWeb/src/datasets/`.

## Campos do JSON
no_entidade, co_entidade, no_uf, sg_uf, co_uf, no_municipio, co_municipio, no_mesorregiao,
co_mesorregiao, no_microrregiao, co_microrregiao, nu_ano_censo, no_regiao, co_regiao,
qt_mat_bas, qt_mat_inf, qt_mat_fund, qt_mat_med, qt_mat_prof, qt_mat_eja, qt_mat_esp.

## Observações
- Fonte: `Tabela_Matricula_2025_V2.csv` (4.624 IEs da PB com dados de matrícula).
- Mesorregião/microrregião vêm das colunas de região geográfica intermediária/imediata
  (o IBGE substituiu as antigas divisões em 2017).
- O CSV usado veio com acentos perdidos (`�`); o `app.py` corrige UF, municípios e regiões.

## Projeto web
Aplicação que consome este JSON: **COLE_AQUI_O_LINK_DO_GITHUB_DO_CensoEscolarWeb**
