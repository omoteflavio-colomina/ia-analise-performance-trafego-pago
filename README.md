# Como utilizar IA para investigar problemas de performance em campanhas de tráfego pago?

Recentemente, desenvolvi um estudo prático utilizando o **Meta Muse** para explorar como a inteligência artificial pode apoiar processos de análise de dados e diagnóstico de campanhas.

O projeto utilizou uma base fictícia com 8 campanhas e 30 dias de dados, totalizando 240 registros.

O objetivo foi além de gerar relatórios: testar a capacidade da IA de identificar padrões, investigar anomalias e estruturar hipóteses a partir de diferentes indicadores.

## Dashboard do estudo

[Ver dashboard interativo do exercício](https://muse.ai/s/dashboard-do-exercicio-ur77nd27crq/5h4D0kK7vvVO8Khh0k-_1CPf3AMcAREefEC5O-sxJsk)

## Etapas do trabalho

### 1. Exploração dos dados

Análise da estrutura da base, validação de consistência e identificação de padrões e comportamentos atípicos.

### 2. Análise comparativa

Comparação de períodos e decomposição do ROAS em seus principais componentes: CPM, CTR, conversão e ticket médio.

### 3. Investigação de causa raiz

Identificação dos dados adicionais necessários para investigar as deteriorações e melhorias observadas nas campanhas.

### 4. Validação de hipóteses

Cruzamento de informações de entrega, criativos, públicos, dispositivos, site e checkout para investigar possíveis explicações para as mudanças de performance.

## Uma das principais descobertas

Na campanha analisada em maior profundidade, a participação de uma combinação específica de conjunto, posicionamento e dispositivo passou de 8,5% para 52,6% das impressões.

A decomposição do CPM indicou que aproximadamente 78% do aumento observado estava associado à mudança na composição da entrega.

Isso demonstrou a importância de não analisar apenas os indicadores consolidados, mas também entender quais fatores compõem o resultado.

## Principal aprendizado

A inteligência artificial pode acelerar a exploração de dados, estruturar análises e ajudar a formular hipóteses. Entretanto, a qualidade das conclusões depende da consistência dos dados, da validação dos cálculos e da capacidade crítica de quem conduz a investigação.

Mais do que utilizar uma ferramenta de IA, o desafio foi transformar dados em perguntas, hipóteses e evidências.

> **Observação:** todos os dados utilizados no projeto são fictícios e simulados. Os resultados demonstram o processo metodológico, não representam resultados de campanhas reais.

## Estrutura do repositório

```text
.
├── data/
│   ├── original/
│   │   └── muse_paid_media_synthetic_data.csv
│   └── simulated/
│       └── experimento04/
│           ├── camp02_criativos_contexto_SIMULADO.csv
│           ├── camp02_entrega_conjunto_posicionamento_dispositivo_SIMULADO.csv
│           ├── camp02_publico_SIMULADO.csv
│           ├── camp02_registro_alteracoes_SIMULADO.csv
│           ├── camp02_site_checkout_produtos_pedidos_SIMULADO.csv
│           └── README.md
├── docs/
│   ├── metodologia.md
│   └── resultados.md
├── results/
│   └── dashboard_exercicio_dados.json
└── scripts/
    └── analise_campanhas.py
```

## Como reproduzir a análise básica

Requer Python 3 e pandas.

```bash
pip install pandas
python scripts/analise_campanhas.py
```

O script valida a estrutura da base original, calcula os indicadores gerais e por campanha, compara as duas metades do período e resume a quebra da CAMP_02 a partir de 20/11/2026.

## Documentação complementar

- [Metodologia](docs/metodologia.md)
- [Resultados detalhados](docs/resultados.md)
- [Base complementar simulada do Experimento 04](data/simulated/experimento04/README.md)

#DataAnalytics #InteligenciaArtificial #MarketingDigital #MetaAds #AnaliseDeDados
