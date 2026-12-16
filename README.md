# Radar DHS: contabilidade e finanças

Notícias das fontes oficiais brasileiras (Receita Federal, Fazenda, Comitê Gestor do IBS, eSocial, Ministério do
Trabalho, Banco Central, IBGE, Senado, Diário Oficial, SEFAZ-PB, CFC) e do Portal Contábeis sobre tributos, reforma
tributária, folha, Simples e economia, com quem se afeta, o que fazer e os prazos.

- `data.json`: as notícias da última leitura. É o que o módulo 📰 Notícias do Elo lê.
- `ROTEIRO.md`: o passo a passo da leitura, seguido pela tarefa agendada do Claude (6h52 e 16h52, horário de João Pessoa).
- `build.py`: valida o `data.json` e monta a página `index.html` a partir de `template.html`.

Para pedir uma leitura fora do horário, abra uma issue com o título **Pedido de atualização** (o botão do Elo faz
isso). Só os pedidos da equipe da DHS são atendidos.
