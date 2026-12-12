# 🌎 Teste de Tipos de Consciência Ambiental

Aplicativo web em **Streamlit**, **em português**, que identifica com um teste de 20 perguntas o
**tipo de consciência ambiental** de cada pessoa em **porcentagens que somam 100 %**.

## Tipos avaliados
| Tipo | Ideia central | Base teórica |
|---|---|---|
| 🌿 Ecocêntrica | Valoriza a natureza por si mesma | Thompson e Barton (1994); Naess (1973) |
| 🏙️ Antropocêntrica | Cuida do meio ambiente pelo bem-estar humano | Thompson e Barton (1994) |
| ⚙️ Tecnocêntrica | Confia na ciência e na tecnologia | O'Riordan (1981) |
| 📣 Ativa / Proativa | Transforma a preocupação em ação coletiva | Stern (2000); Gomera (2008) |
| 😐 Apática / Indiferente | Pouco interesse ou responsabilidade ambiental | Thompson e Barton (1994) |

## Funções
- Teste de 20 perguntas; cada resposta vale 5 % e o resultado sempre soma 100 %.
- Gráficos: rosca, barras, barra única do perfil e índice de compromisso ambiental.
- Tipo dominante, tipo de perfil, características, pontos fortes, aspectos a melhorar e recomendações.
- Registro do grupo com perfil médio, contagem por tipo dominante e comparação por pessoa (CSV).
- Download do relatório individual em HTML (com gráficos) e CSV.

## Arquivos (apenas 3 obrigatórios)
```
app.py              ← todo o aplicativo (um único arquivo)
requirements.txt    ← streamlit, altair, pandas
README.md
.streamlit/config.toml   (opcional: cores verdes)
```

## Enviar para o GitHub
1. Crie um repositório novo e público em https://github.com/new (ex.: `consciencia-ambiental`).
2. **Add file → Upload files** → arraste `app.py`, `requirements.txt` e `README.md` → **Commit changes**.
   Os arquivos devem ficar na raiz do repositório, não dentro de outra pasta.
3. Se reutilizar um repositório anterior, apague os arquivos antigos (`textos.py`, requirements anterior).

## Publicar no Streamlit Community Cloud
1. Acesse https://share.streamlit.io com sua conta do GitHub.
2. Se já existir um app com erro: menu ⋮ → **Delete**.
3. **Create app** → escolha o repositório, a branch `main` e o arquivo `app.py`.
4. **Advanced settings → Python 3.12** → **Save** → **Deploy**.

## Executar no computador
```bash
pip install -r requirements.txt
streamlit run app.py
```

*Teste orientativo com fins educacionais; não substitui um instrumento psicométrico validado.*
