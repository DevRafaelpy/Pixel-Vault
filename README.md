# 👾 PixelVault - Sua Coleção Gamer

Aplicativo desktop desenvolvido em **Python** com **Tkinter** e **SQLite** para organizar sua biblioteca de jogos, registrar notas, acompanhar o status de progresso e visualizar estatísticas em tempo real com tema retrô/neon.

---

## ✨ Funcionalidades

- **Persistência local com SQLite:** cria automaticamente o banco `pixel_vault.db` e a tabela `games`, populando registros iniciais caso o banco esteja vazio.
- **Cadastro de jogos:** modal interativo para adicionar novos títulos com **Nome**, **Plataforma** (`PC`, `PlayStation 5`, `Xbox Series`, `Nintendo Switch`, `Retro`, `Outro`), **Gênero**, **Nota** (`0` a `10` com incremento de `0.5`) e **Status** (`Na Fila ⏳`, `Jogando 🎮`, `Zerado 🏆`).
- **Remoção de registros:** exclui o jogo selecionado na tabela diretamente do banco de dados após confirmação.
- **Busca em tempo real:** filtra a tabela dinamicamente conforme você digita o título do jogo.
- **Barra de estatísticas:** exibe em tempo real o **Total de jogos**, quantidade de **Zerados**, **Nota Média** e uma barra de progresso com a **Taxa Zerada (%)**.

---

## 🖼️ Capturas de Tela

### Tela Principal
![Tela Principal do PixelVault](pixelvault-principal.png)

### Busca em Tempo Real & Cadastro de Jogos
| Busca Filtrada | Cadastro de Novo Jogo |
| :---: | :---: |
| ![Busca no PixelVault](pixelvault-busca.png) | ![Cadastro no PixelVault](pixelvault-cadastro.png) |

---

## 🛠️ Tecnologias Utilizadas

- **Python 3** (biblioteca padrão: `tkinter`, `sqlite3`)
- **SQLite** (`pixel_vault.db`)

---

## 🚀 Como Executar

1. Clone ou baixe o repositório:
   ```bash
   git clone [https://github.com/DevRafaelpy/SEU-REPOSITORIO.git](https://github.com/DevRafaelpy/SEU-REPOSITORIO.git)
