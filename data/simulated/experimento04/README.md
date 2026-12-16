# Experimento 04 — Base complementar SIMULADA da CAMP_02

**Aviso:** todos os dados complementares desta pasta são fictícios e foram criados exclusivamente para testar o processo de investigação. Eles não descrevem uma conta, campanha, site ou empresa real.

## Objetivo da simulação

A base complementar foi construída para ser coerente com os totais diários da CAMP_02 na base fictícia original, comparando 01–19/11/2026 com 20–30/11/2026.

As tabelas de entrega, criativos e público reconciliam diariamente com a base original em investimento, impressões, alcance alocado, cliques, add_to_cart, compras e receita. A tabela de site/pedidos simula uma captura de backend equivalente a aproximadamente 95% das compras e da receita atribuídas, nos dois períodos.

## Arquivos

- `camp02_entrega_conjunto_posicionamento_dispositivo_SIMULADO.csv`: data × conjunto × posicionamento × dispositivo.
- `camp02_criativos_contexto_SIMULADO.csv`: data × criativo × contexto de entrega.
- `camp02_publico_SIMULADO.csv`: data × segmento de público.
- `camp02_site_checkout_produtos_pedidos_SIMULADO.csv`: data × dispositivo × produto, com sessões, funil do site, checkout, pedidos, preço, desconto, estoque e qualidade de eventos.
- `camp02_registro_alteracoes_SIMULADO.csv`: eventos fictícios de alteração, incluindo eventos-isca para testar hipóteses alternativas.

## Limitações da construção

- O alcance por segmento é uma alocação simulada para reconciliar o total diário; em dados reais, alcance não é aditivo entre segmentos.
- Pequenas contagens de add_to_cart e compras tornam taxas por célula voláteis.
- A simulação contém mecanismos plantados para fins didáticos. Encontrá-los valida o método de cruzamento dentro do exercício, não prova uma causa no mundo real.
- Associação temporal e decomposição contábil não equivalem a prova causal.
