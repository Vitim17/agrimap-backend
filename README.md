# AgriMap Backend API

Backend API para o sistema AgriMap desenvolvido com FastAPI.

## 🚀 Funcionalidades

- **API REST** com FastAPI
- **Dados mock** de NDVI, clima e alertas
- **CORS configurado** para frontend
- **Documentação automática** com Swagger

## 📁 Estrutura do Projeto

```
agrimap-backend/
│
├── main.py                 # Arquivo principal da API
├── data/                   # Dados mock em JSON
│   ├── ndvi_mock.json     # Dados de NDVI dos campos
│   ├── weather_mock.json  # Dados meteorológicos
│   ├── alerts_mock.json   # Alertas do sistema
│   └── yield_mock.json    # Dados de produtividade
├── requirements.txt        # Dependências Python
├── .gitignore             # Arquivos ignorados pelo Git
└── README.md              # Este arquivo
```

## 🛠️ Instalação

1. **Clone o repositório:**
   ```bash
   git clone <url-do-repositorio>
   cd agrimap-backend
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute o servidor:**
   ```bash
   # Opção 1: Comando direto
   python main.py
   
   # Opção 2: Com uvicorn (recomendado para desenvolvimento)
   uvicorn main:app --reload
   ```

A API estará disponível em: `http://localhost:8001`

## 📚 Endpoints Disponíveis

### Endpoints Gerais
- `GET /` - Informações da API
- `GET /docs` - Documentação Swagger UI
- `GET /redoc` - Documentação ReDoc

### Endpoints de Dados
- `GET /ndvi` - Dados de NDVI
- `GET /weather` - Dados meteorológicos
- `GET /alerts` - Alertas do sistema
- `GET /yield` - Dados de produtividade das fazendas

## 🌐 URLs

- **API:** `http://localhost:8001`
- **Swagger UI:** `http://localhost:8001/docs`
- **ReDoc:** `http://localhost:8001/redoc`

## 📊 Dados Mock

Os arquivos JSON na pasta `data/` contêm dados de exemplo para:
- **NDVI**: Índices de vegetação dos campos agrícolas
- **Weather**: Dados meteorológicos e precipitação
- **Alerts**: Alertas de pragas, doenças e condições climáticas
- **Yield**: Dados históricos de produtividade das fazendas (sacas/hectare)

## 🔧 Tecnologias Utilizadas

- **FastAPI** - Framework web moderno e rápido
- **Uvicorn** - Servidor ASGI
- **Python 3.8+** - Linguagem de programação

## 📝 Licença

Este projeto está sob a licença MIT.
