
# Análise de Componentes Simétricas de Fortescue

Este repositório implementa, em **Python**, a decomposição de Fortescue para análise de tensões trifásicas desequilibradas.  
O projeto inclui visualização gráfica dos **fasores** e das **formas de onda no tempo**, bem como a **reconstrução das tensões** a partir das componentes simétricas.

## 📂 Estrutura do Projeto

```

fortescue/
│
├── main.py        # Código principal de cálculo e visualização
└── README.md      # Este arquivo

````

## 📌 Funcionalidades

- Cálculo das componentes **zero**, **positiva** e **negativa** a partir de tensões trifásicas.
- Plotagem dos fasores originais e das componentes simétricas.
- Geração das formas de onda no tempo.
- Reconstrução das tensões originais para verificação da decomposição.

## 🛠️ Requisitos

- Python 3.8+
- Bibliotecas:
  - `numpy`
  - `matplotlib`

Para instalar as dependências:
```bash
pip install numpy matplotlib
````

## 🚀 Como Executar

Clone este repositório e execute o script `main.py`:

```bash
git clone https://github.com/vitor-souza-ime/fortescue.git
cd fortescue
python main.py
```

## 📊 Saídas do Programa

1. **Impressão no console** das magnitudes e ângulos das componentes simétricas:

   ```
   Componente sequência zero (V0): 11.08 ∠ -116.81°
   Componente sequência positiva (V1): 219.27 ∠ 3.18°
   Componente sequência negativa (V2): 16.22 ∠ -8.05°
   ```

2. **Figura 1**:

   * Fasores originais (tensões desequilibradas)
   * Fasores das componentes simétricas

3. **Figura 2**:

   * Formas de onda originais
   * Formas de onda das componentes simétricas
   * Formas de onda reconstruídas

## 📚 Referência Teórica

A decomposição de Fortescue é um método utilizado para analisar sistemas trifásicos desequilibrados, separando-os em:

* **Componente de sequência zero**
* **Componente de sequência positiva**
* **Componente de sequência negativa**

Mais informações: [Teorema de Fortescue – Wikipedia](https://pt.wikipedia.org/wiki/Teorema_de_Fortescue)
