"""
CensoEscolarDataApp
-------------------
Extrai as Instituições de Ensino (IE) da Paraíba (PB) dos microdados do
Censo Escolar 2025 (INEP) e gera um arquivo JSON.

Como usar:
    1) pip install -r requirements.txt
    2) Coloque os microdados em:
       dados/arquivos_do_censo/microdados_censo_escolar_2025_v2/dados/
    3) python app.py

Saída:
    dados/processados/instituicoes_ensino_pb_2025.json
    (se a pasta ../CensoEscolarWeb existir, o JSON também é copiado para
     ../CensoEscolarWeb/src/datasets/)
    db.json  -> banco da API (json-server): instituicoesensino + estados + municipios

API:
    npm install
    npm start   (http://localhost:5000)
"""
import json
import shutil
from pathlib import Path

import pandas as pd

# ---------------------------------------------------------------- caminhos
BASE_DIR = Path(__file__).resolve().parent

ARQUIVO_CSV = (
    BASE_DIR / "dados" / "arquivos_do_censo" / "microdados_censo_escolar_2025_v2"
    / "dados" / "Tabela_Matricula_2025_V2.csv"
)
ARQUIVO_JSON = BASE_DIR / "dados" / "processados" / "instituicoes_ensino_pb_2025.json"
PASTA_WEB = BASE_DIR.parent / "CensoEscolarWeb" / "src" / "datasets"

# UFs e municípios do IBGE (copiados do dataset do projeto minhaappreactjs20262)
ARQUIVO_DATASET = BASE_DIR / "dataset" / "db.json"
# Banco da API (json-server): reúne as três coleções
ARQUIVO_DB_API = BASE_DIR / "db.json"

UF = "PB"

# ------------------------------------------------------------------ campos
# campo do JSON -> coluna do CSV do INEP
# Obs.: desde 2017 o IBGE usa "região geográfica intermediária/imediata" no
# lugar de mesorregião/microrregião; o Censo 2025 traz as colunas com esses nomes.
CAMPOS = {
    "no_entidade": "NO_ENTIDADE",
    "co_entidade": "CO_ENTIDADE",
    "no_uf": "NO_UF",
    "sg_uf": "SG_UF",
    "co_uf": "CO_UF",
    "no_municipio": "NO_MUNICIPIO",
    "co_municipio": "CO_MUNICIPIO",
    "no_mesorregiao": "NO_REGIAO_GEOG_INTERM",
    "co_mesorregiao": "CO_REGIAO_GEOG_INTERM",
    "no_microrregiao": "NO_REGIAO_GEOG_IMED",
    "co_microrregiao": "CO_REGIAO_GEOG_IMED",
    "nu_ano_censo": "NU_ANO_CENSO",
    "no_regiao": "NO_REGIAO",
    "co_regiao": "CO_REGIAO",
    "qt_mat_bas": "QT_MAT_BAS",
    "qt_mat_inf": "QT_MAT_INF",
    "qt_mat_fund": "QT_MAT_FUND",
    "qt_mat_med": "QT_MAT_MED",
    "qt_mat_prof": "QT_MAT_PROF",
    "qt_mat_eja": "QT_MAT_EJA",
    "qt_mat_esp": "QT_MAT_ESP",
}
CAMPOS_TEXTO = {
    "no_entidade", "no_uf", "sg_uf", "no_municipio",
    "no_mesorregiao", "no_microrregiao", "no_regiao",
}

# ------------------------------------------- correção de caracteres perdidos
# O CSV desta extração veio com acentos já trocados por "�" (U+FFFD).
# Os municípios são corrigidos pelo CÓDIGO IBGE (mais seguro que comparar texto).
MUNICIPIOS = {
    2500106: "Água Branca", 2500577: "Algodão de Jandaíra", 2500700: "São João do Rio do Peixe",
    2500809: "Araçagi", 2501153: "Areia de Baraúnas", 2501351: "Assunção",
    2501401: "Baía da Traição", 2501534: "Baraúna", 2501708: "Barra de São Miguel",
    2501906: "Belém", 2502003: "Belém do Brejo do Cruz", 2502409: "Bonito de Santa Fé",
    2502508: "Boqueirão", 2503001: "Caaporã", 2503308: "Cachoeira dos Índios",
    2503605: "Caiçara", 2503803: "Caldas Brandão", 2503902: "Camalaú",
    2504074: "Caraúbas", 2504306: "Catolé do Rocha", 2504355: "Caturité",
    2504405: "Conceição", 2504900: "Cruz do Espírito Santo", 2505105: "Cuité",
    2505238: "Cuité de Mamanguape", 2505352: "Damião", 2505709: "Dona Inês",
    2506004: "Esperança", 2506400: "Gurinhém", 2506509: "Gurjão", 2506806: "Ingá",
    2507309: "Jacaraú", 2507408: "Jericó", 2507507: "João Pessoa", 2507606: "Juarez Távora",
    2507804: "Junco do Seridó", 2508703: "Mãe d'Água", 2509008: "Manaíra",
    2509057: "Marcação", 2509156: "Marizópolis", 2509396: "Maturéia",
    2510402: "Olho d'Água", 2511301: "Piancó", 2511400: "Picuí", 2511608: "Pilões",
    2511707: "Pilõezinhos", 2512036: "Poço Dantas", 2512077: "Poço de José de Moura",
    2512408: "Puxinanã", 2512705: "Remígio", 2512721: "Pedro Régis", 2512747: "Riachão",
    2512754: "Riachão do Bacamarte", 2512762: "Riachão do Poço",
    2512788: "Riacho de Santo Antônio", 2513109: "Salgado de São Félix",
    2513158: "Santa Cecília", 2513356: "Santa Inês", 2513851: "Santo André",
    2513901: "São Bento", 2513927: "São Bentinho", 2513943: "São Domingos do Cariri",
    2513968: "São Domingos", 2513984: "São Francisco", 2514008: "São João do Cariri",
    2514107: "São João do Tigre", 2514206: "São José da Lagoa Tapada",
    2514305: "São José de Caiana", 2514404: "São José de Espinharas",
    2514453: "São José dos Ramos", 2514503: "São José de Piranhas",
    2514552: "São José de Princesa", 2514602: "São José do Bonfim",
    2514651: "São José do Brejo do Cruz", 2514701: "São José do Sabugi",
    2514800: "São José dos Cordeiros", 2514909: "São Mamede", 2515005: "São Miguel de Taipu",
    2515104: "São Sebastião de Lagoa de Roça", 2515203: "São Sebastião do Umbuzeiro",
    2515302: "Sapé", 2515401: "São Vicente do Seridó", 2515930: "Sertãozinho",
    2516003: "Solânea", 2516151: "Sossêgo", 2516300: "Sumé", 2516508: "Taperoá",
    2516755: "Tenório", 2516904: "Uiraúna", 2517100: "Várzea", 2517209: "Vieirópolis",
    2517407: "Zabelê",
}
REGIOES = {
    "Jo\ufffdo Pessoa": "João Pessoa",
    "Sum\ufffd": "Sumé",
    "Cuit\ufffd - Nova Floresta": "Cuité - Nova Floresta",
    "Catol\ufffd do Rocha - S\ufffdo Bento": "Catolé do Rocha - São Bento",
}
CARACTERE_PERDIDO = "\ufffd"


def carregar_paraiba() -> pd.DataFrame:
    """Lê o CSV em blocos (economiza memória) e mantém só as linhas da PB."""
    if not ARQUIVO_CSV.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {ARQUIVO_CSV}")

    blocos = pd.read_csv(
        ARQUIVO_CSV,
        sep=";",
        usecols=list(CAMPOS.values()),
        encoding="utf-8",
        encoding_errors="replace",
        chunksize=50_000,
        low_memory=False,
    )
    return pd.concat((b[b["SG_UF"] == UF] for b in blocos), ignore_index=True)


def corrigir_nomes(df: pd.DataFrame) -> pd.DataFrame:
    df["NO_UF"] = df["NO_UF"].replace({"Para\ufffdba": "Paraíba"})
    df["NO_MUNICIPIO"] = df.apply(
        lambda linha: MUNICIPIOS.get(linha["CO_MUNICIPIO"], linha["NO_MUNICIPIO"]), axis=1
    )
    for coluna in ("NO_REGIAO_GEOG_INTERM", "NO_REGIAO_GEOG_IMED"):
        df[coluna] = df[coluna].replace(REGIOES)

    # "PROF�", "SR�", "DR�"... são o ordinal feminino "ª"; "1�" é o masculino "º"
    df["NO_ENTIDADE"] = (
        df["NO_ENTIDADE"]
        .str.replace(r"(PROF|SRA|SR|DRA|DR|M)\ufffd", r"\1ª", regex=True)
        .str.replace(r"(\d)\ufffd", r"\1º", regex=True)
    )
    return df


def montar_registros(df: pd.DataFrame) -> list[dict]:
    """Renomeia para os campos do JSON, ajusta tipos, cria o id e devolve a lista de dicts."""
    df = df.rename(columns={v: k for k, v in CAMPOS.items()})[list(CAMPOS)]
    for coluna in df.columns:
        if coluna in CAMPOS_TEXTO:
            df[coluna] = df[coluna].astype(str).str.strip()
        else:
            df[coluna] = pd.to_numeric(df[coluna], errors="coerce").fillna(0).astype(int)
    registros = df.to_dict(orient="records")
    # id sequencial (1, 2, 3...) na ordem do arquivo; é usado para excluir/editar no site
    return [{"id": numero, **registro} for numero, registro in enumerate(registros, start=1)]


def gerar_db_api(registros: list[dict]) -> None:
    """Junta as IEs com as UFs e municípios do dataset num único db.json (API do json-server)."""
    with open(ARQUIVO_DATASET, encoding="utf-8") as arquivo:
        dataset = json.load(arquivo)

    db = {
        "instituicoesensino": registros,
        "estados": dataset["estados"],
        "municipios": dataset["municipios"],
    }
    with open(ARQUIVO_DB_API, "w", encoding="utf-8") as arquivo:
        json.dump(db, arquivo, ensure_ascii=False, indent=2)
    print(
        f"API: {ARQUIVO_DB_API.name} com {len(registros)} IEs, "
        f"{len(db['estados'])} UFs e {len(db['municipios'])} municípios"
    )


def main() -> None:
    print("--- LENDO MICRODADOS ---")
    df = carregar_paraiba()
    print(f"Instituições da {UF} com dados de matrícula: {len(df)}")

    print("--- CORRIGINDO NOMES ---")
    df = corrigir_nomes(df)
    registros = montar_registros(df)

    restantes = sum(CARACTERE_PERDIDO in str(v) for r in registros for v in r.values())
    print(f"Valores ainda com caractere perdido na origem: {restantes}")

    print("--- GERANDO JSON ---")
    ARQUIVO_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(ARQUIVO_JSON, "w", encoding="utf-8") as arquivo:
        json.dump(registros, arquivo, ensure_ascii=False, indent=2)
    print(f"JSON criado: {ARQUIVO_JSON}")

    gerar_db_api(registros)

    if PASTA_WEB.parent.exists():
        PASTA_WEB.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ARQUIVO_JSON, PASTA_WEB / ARQUIVO_JSON.name)
        print(f"JSON copiado para o projeto web: {PASTA_WEB / ARQUIVO_JSON.name}")

    print(f"Total de instituições exportadas: {len(registros)}")


if __name__ == "__main__":
    main()
