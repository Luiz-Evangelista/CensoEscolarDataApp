# API de UFs e Municípios do Brasil (json-server)
 
Conjunto de dados para o [json-server](https://github.com/typicode/json-server) com as **27 Unidades da Federação** e os **5.571 municípios** brasileiros, identificados pelos códigos oficiais do IBGE.
 
## Estrutura do `db.json`
 
```json
{
  "estados": [
    { "id": 25, "sigla": "PB", "nome": "Paraíba", "regiao": "Nordeste" }
  ],
  "municipios": [
    { "id": 2501500, "nome": "Bananeiras", "uf_id": 25 }
  ]
}
```
 
| Recurso      | Campo    | Descrição                                                        |
|--------------|----------|------------------------------------------------------------------|
| `estados`    | `id`     | Código IBGE da UF (2 dígitos)                                    |
|              | `sigla`  | Sigla da UF (ex.: `PB`)                                          |
|              | `nome`   | Nome da UF                                                       |
|              | `regiao` | `Norte`, `Nordeste`, `Centro-Oeste`, `Sudeste` ou `Sul`          |
| `municipios` | `id`     | Código IBGE do município (7 dígitos; os 2 primeiros são a UF)    |
|              | `nome`   | Nome do município                                                |
|              | `uf_id`  | Código IBGE da UF a que o município pertence                     |
 
> A coleção se chama `estados` (e não `ufs`) para que a rota seja `/estados/35`. O json-server cria as rotas a partir do nome de cada chave do `db.json`.
 
---
 
## Requisições
 
As requisições básicas funcionam igual nas duas versões.
 
### Estados
 
```http
### Listar todas as UFs
GET http://localhost:3000/estados
 
### Buscar uma UF pelo código IBGE
GET http://localhost:3000/estados/35
 
### Buscar uma UF pela sigla
GET http://localhost:3000/estados?sigla=PB
 
### Listar as UFs de uma região
GET http://localhost:3000/estados?regiao=Nordeste
 
### Listar as UFs em ordem alfabética
GET http://localhost:3000/estados?_sort=nome
```
 
### Municípios
 
```http
### Listar os municípios de uma UF (pelo código IBGE da UF)
GET http://localhost:3000/municipios?uf_id=35
 
### Buscar um município pelo código IBGE
GET http://localhost:3000/municipios/3550308
 
### Buscar um município pelo nome exato
GET http://localhost:3000/municipios?nome=Bananeiras
 
### Municípios de uma UF em ordem alfabética
GET http://localhost:3000/municipios?uf_id=25&_sort=nome
```
 
> Para listar municípios pela **sigla** (ex.: `PB`), faça duas chamadas: primeiro `GET /estados?sigla=PB` para obter o `id` (25) e depois `GET /municipios?uf_id=25`.
 
---
 
## Exemplos de uso
 
### JavaScript (fetch)
 
```js
const API = 'http://localhost:3000';
 
// Preencher um <select> de UFs
const estados = await fetch(`${API}/estados?_sort=nome`).then(r => r.json());
 
// Carregar os municípios quando a UF for escolhida
async function carregarMunicipios(ufId) {
  return fetch(`${API}/municipios?uf_id=${ufId}&_sort=nome`).then(r => r.json());
}
```
 

 
---
 
### Quantidade de municípios por UF
 
| UF | Qtd | UF | Qtd | UF | Qtd |
|----|----:|----|----:|----|----:|
| AC | 22  | MA | 217 | RJ | 92  |
| AL | 102 | MG | 853 | RN | 167 |
| AM | 62  | MS | 79  | RO | 52  |
| AP | 16  | MT | 142 | RR | 15  |
| BA | 417 | PA | 144 | RS | 497 |
| CE | 184 | PB | 223 | SC | 295 |
| DF | 1   | PE | 185 | SE | 75  |
| ES | 78  | PI | 224 | SP | 645 |
| GO | 246 | PR | 399 | TO | 139 |
 