# CensoEscolarDataApp

## Sobre o projeto

O CensoEscolarDataApp é uma aplicação desenvolvida em Python para organizar, processar e atualizar os dados das instituições de ensino da Paraíba, referentes ao Censo Escolar 2025.

O projeto tem como objetivo preparar os dados e disponibilizá-los para utilização no CensoEscolarWeb, desenvolvido em React.

## Tecnologias utilizadas

- **Python:** responsável pelo processamento e atualização dos dados.
- **JSON:** utilizado para armazenar e organizar as informações.
- **JSON Server:** utilizado para disponibilizar os dados através de uma API REST.

## Estrutura do projeto

### `app.py`

É o arquivo principal da aplicação. Responsável por automatizar o processo de atualização dos dados.

Suas principais funções são:
- Carregar as instituições do arquivo JSON processado.
- Atualizar o banco de dados da API.
- Preservar as informações de estados e municípios.
- Copiar os dados atualizados para o projeto Web.

### `dados/processados`

Armazena os dados das instituições de ensino após o processamento.

Arquivo utilizado:
- `instituicoes_ensino_pb_2025.json`

### `dataset/db.json`

É o banco de dados utilizado pelo JSON Server, contendo três coleções:

- `instituicoesensino`: dados das instituições de ensino.
- `estados`: informações dos estados brasileiros.
- `municipios`: informações dos municípios brasileiros.

## Como executar o projeto

**1. Instalar as dependências:**

```bash
npm install
```

**2. Executar o processamento dos dados:**

```bash
python app.py
```

**3. Iniciar o servidor da API:**

```bash
npm start
```

## Endpoints da API

Após iniciar o JSON Server, os dados ficam disponíveis em:

- Instituições: `http://localhost:5000/instituicoesensino`
- Estados: `http://localhost:5000/estados`
- Municípios: `http://localhost:5000/municipios`

## Integração com o CensoEscolarWeb

O DataApp é responsável por preparar e atualizar os dados, enquanto o CensoEscolarWeb utiliza essas informações para apresentar e gerenciar as instituições de ensino.

Essa integração permite manter os dados organizados e facilita a comunicação entre o processamento em Python e a aplicação Web.

## Resultado

O projeto automatiza a atualização dos dados do Censo Escolar da Paraíba, disponibilizando as informações através de uma API para serem utilizadas no sistema Web.
