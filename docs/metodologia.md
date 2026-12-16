# Metodologia

## Objetivo

Testar como um agente de IA pode apoiar a exploração, a comparação, a formulação de hipóteses e a validação de explicações em uma base fictícia de campanhas de tráfego pago.

O estudo não teve como objetivo recomendar alterações de orçamento nem provar causalidade a partir de associação temporal.

## Base original

- Período: 01 a 30/11/2026.
- Unidade de observação: campanha-dia.
- Campanhas: 8.
- Registros: 240.
- Variáveis: data, campanha, tipo, investimento, impressões, alcance, cliques no link, adições ao carrinho, compras e receita.

A validação encontrou grade completa de campanha-dia, sem valores ausentes, duplicidades ou inconsistências lógicas básicas do funil.

## Indicadores derivados

Os indicadores foram calculados de forma ponderada pelos totais do período:

- CPM = investimento / impressões × 1.000;
- CTR = cliques / impressões;
- CPC = investimento / cliques;
- clique → carrinho = adições ao carrinho / cliques;
- carrinho → compra = compras / adições ao carrinho;
- clique → compra = compras / cliques;
- CPA = investimento / compras;
- ROAS = receita / investimento;
- ticket médio = receita / compras.

## Decomposição do ROAS

A análise comparativa utilizou a identidade contábil:

```text
ROAS = (1.000 / CPM) × CTR × conversão clique→compra × ticket médio
```

Essa decomposição mostra quais componentes acompanharam a variação do ROAS. Ela não prova que um componente causou a variação.

## Investigação de causa raiz

Para cada anomalia, foram separados:

1. fatos observados;
2. hipóteses;
3. dados adicionais necessários;
4. análises capazes de confirmar, enfraquecer ou descartar cada hipótese;
5. limitações da evidência.

As dimensões consideradas incluíram conjunto de anúncios, criativo, público, posicionamento, dispositivo, frequência, página de destino, checkout, produto, preço, estoque, pedidos, atribuição e registro de alterações.

## Experimento 04 — dados complementares simulados

Para testar o cruzamento de fontes, foi criada uma base complementar explicitamente fictícia para a CAMP_02, reconciliada com os totais diários da base original.

As tabelas simuladas cobrem:

- entrega por conjunto, posicionamento e dispositivo;
- criativos por contexto de entrega;
- segmentos de público;
- sessões, checkout, produtos, preços e pedidos;
- registro fictício de alterações.

A decomposição shift-share separou a variação dos indicadores em:

- efeito de mix: mudança da participação dos segmentos;
- efeito dentro dos segmentos: mudança das taxas internas;
- interação entre mix e taxas.

Como os mecanismos foram plantados na simulação, recuperá-los valida o processo de investigação dentro do exercício. Isso não constitui evidência sobre campanhas reais.

## Limitações

- A base original não contém margem, custos variáveis ou lucro; portanto, ROAS e CPA não comprovam rentabilidade.
- Não há modelo ou janela de atribuição na base original.
- Alcance somado entre dias e campanhas não representa pessoas únicas.
- Apenas 30 dias não permitem separar tendência, sazonalidade e ruído com segurança.
- Pequenas contagens diárias de compras tornam CPA e ROAS diários voláteis.
- Associação, coincidência temporal e decomposição contábil não equivalem a prova causal.
