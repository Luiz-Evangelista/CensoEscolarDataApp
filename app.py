
"""
CensoEscolarDataApp

Lê as instituições processadas do Censo Escolar 2025,
organiza os dados com Pandas e atualiza o banco da API.
"""

import json
import shutil
from pathlib import Path

import pandas as pd

# Caminhos dos arquivos
BASE_DIR = Path(__file__).resolve().parent

ARQUIVO_JSON = (
    BASE_DIR / "dados" / "processados"
    / "instituicoes_ensino_pb_2025.json"
)

ARQUIVO_DB_API = BASE_DIR / "dataset" / "db.json"

PASTA_WEB = (
    BASE_DIR.parent / "CensoEscolarWeb" / "src" / "datasets"
)


def carregar_instituicoes():
    """Carrega o JSON processado utilizando Pandas."""

    if not ARQUIVO_JSON.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {ARQUIVO_JSON}"
        )

    df = pd.read_json(ARQUIVO_JSON, orient="records")

    # Verifica se o arquivo possui os campos essenciais
    campos_obrigatorios = [
        "id",
        "no_entidade",
        "co_entidade",
        "no_uf",
        "sg_uf",
        "co_uf",
        "no_municipio",
        "co_municipio",
        "nu_ano_censo",
        "qt_mat_bas"
    ]

    ausentes = [
        campo for campo in campos_obrigatorios
        if campo not in df.columns
    ]

    if ausentes:
        raise ValueError(
            f"Campos ausentes no JSON: {ausentes}"
        )

    return df.to_dict(orient="records")


def atualizar_banco(registros):
    """Atualiza as instituições e preserva estados e municípios."""

    if not ARQUIVO_DB_API.exists():
        raise FileNotFoundError(
            f"Banco não encontrado: {ARQUIVO_DB_API}"
        )

    with open(ARQUIVO_DB_API, "r", encoding="utf-8") as arquivo:
        banco = json.load(arquivo)

    # Confere se as coleções necessárias existem
    for colecao in ("estados", "municipios"):
        if colecao not in banco:
            raise ValueError(
                f"A coleção '{colecao}' não existe no banco."
            )

    # Substitui somente as instituições
    banco["instituicoesensino"] = registros

    with open(ARQUIVO_DB_API, "w", encoding="utf-8") as arquivo:
        json.dump(
            banco,
            arquivo,
            ensure_ascii=False,
            indent=2
        )

    print("Banco da API atualizado com sucesso!")
    print(f"Instituições: {len(registros)}")
    print(f"Estados preservados: {len(banco['estados'])}")
    print(f"Municípios preservados: {len(banco['municipios'])}")


def copiar_para_web():
    """Copia o JSON processado para o projeto React."""

    if PASTA_WEB.parent.exists():
        PASTA_WEB.mkdir(parents=True, exist_ok=True)

        shutil.copy2(
            ARQUIVO_JSON,
            PASTA_WEB / ARQUIVO_JSON.name
        )

        print("JSON copiado para o projeto Web.")


def main():
    print("--- CARREGANDO INSTITUIÇÕES ---")

    registros = carregar_instituicoes()

    print(f"Instituições carregadas: {len(registros)}")

    print("--- ATUALIZANDO BANCO DA API ---")

    atualizar_banco(registros)

    print("--- COPIANDO DADOS PARA O REACT ---")

    copiar_para_web()

    print("--- PROCESSAMENTO CONCLUÍDO ---")


if __name__ == "__main__":
    main()
