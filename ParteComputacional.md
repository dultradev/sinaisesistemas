# Projeto 5 — Parte II: Recurso Computacional

# Análise no Domínio de Laplace ($s$): Causalidade, Estabilidade, Polos, Zeros e RDC

> **Grupo:** Leonardo Magalhães, Marcos Paulo, Rafael Guerra, Rian Dultra e Vinicius Fernandes  
> **Professor:** Artur Passos Dias Lima  
> **Disciplina:** Sinais e Sistemas  
> **Código-fonte:** [Projeto5.py](Projeto5.py)  
> **Referências:** [Proj5.md](Proj5.md) · [ParteEscritaProj5.md](ParteEscritaProj5.md)

---

## 1. Objetivo e Diretriz Computacional

Conforme especificado na Parte II de [Proj5.md](Proj5.md), foi desenvolvido o programa genérico [Projeto5.py](Projeto5.py) em Python (utilizando `numpy` e `matplotlib`), capaz de receber como entrada os coeficientes polinomiais de **qualquer** Função de Transferência racional de $n$-ésima ordem no domínio de Laplace (condições iniciais nulas):

$$H(s) = \frac{Y(s)}{X(s)} = \frac{\sum_{j=0}^{m} b_j s^j}{\sum_{i=0}^{n} a_i s^i}$$

A partir dos vetores de entrada `b` (numerador) e `a` (denominador) em ordem decrescente de potências de $s$, o programa gera automaticamente todas as saídas exigidas:

1. **Análise de causalidade e estabilidade (BIBO) no domínio $s$;**
2. **Diagrama no plano complexo $s$** (com polos, zeros, eixo imaginário $j\omega$, fronteira e região da RDC);
3. **Listagem completa de polos, zeros e Região de Convergência (RDC / ROC).**

---

## 2. Estrutura e Funcionamento do Script (`Projeto5.py`)

O código foi modularizado em quatro blocos principais:

| Componente em `Projeto5.py` | Responsabilidade |
| :--- | :--- |
| `limpar_coeficientes(coeffs)` | Remove zeros à esquerda para identificar corretamente os graus reais $m$ e $n$ de $B(s)$ e $A(s)$. |
| `analisar_sistema(b, a, nome)` | Calcula raízes (`np.roots`), classifica causalidade ($m \le n$), determina a RDC causal ($\operatorname{Re}(s) > \sigma_{\max}$) e avalia estabilidade BIBO (incluindo detecção de polos no SPD e multiplicidade sobre o eixo $j\omega$). |
| `imprimir_relatorio(res)` | Formata e imprime no terminal o diagnóstico completo de zeros, polos, RDC, causalidade e estabilidade. |
| `plotar_plano_s(...)` / `plotar_comparativo(...)` | Gera o diagrama no plano $s$ com painel completo + ampliação automática na região da origem (quando o polo dominante é muito próximo de $0$) e o comparativo entre cenários. |

### Critérios Matemáticos Implementados no Domínio $s$

- **Zeros e Polos:** raízes de $B(s) = 0$ (zeros finitos, marcados com `○`) e de $A(s) = 0$ (polos, marcados com `×`), ordenados da maior para a menor parte real (destacando o polo dominante em $p_1$).
- **Causalidade:** um sistema LTI racional causal deve ser **próprio** ($m \le n$) e possuir RDC dada pelo semiplano aberto à direita do polo de maior parte real:
  $$\text{RDC} = \left\{ s \in \mathbb{C} \;\middle|\; \operatorname{Re}(s) > \sigma_{\max} \right\}, \qquad \sigma_{\max} = \max_i \operatorname{Re}(p_i)$$
  - Se $m < n$: sistema **estritamente próprio** (causal e fisicamente realizável);
  - Se $m = n$: sistema **próprio** (causal com termo de transmissão direta);
  - Se $m > n$: sistema **impróprio** (não causal / requer derivação pura).
- **Estabilidade BIBO:** um sistema LTI é estável BIBO se, e somente se, sua **RDC incluir o eixo imaginário $j\omega$** ($\operatorname{Re}(s) = 0$). Para um sistema causal ($m \le n$), isso equivale a verificar:
  - Todos os polos com $\operatorname{Re}(p_i) < 0$ ($\sigma_{\max} < 0$, todos no Semiplano Esquerdo — **SPE**) $\implies$ **Estável (BIBO)**;
  - Algum polo com $\operatorname{Re}(p_i) > 0$ (no Semiplano Direito — **SPD**) $\implies$ **Instável**;
  - Polos simples sobre o eixo $j\omega$ ($\operatorname{Re}(p_i) = 0$) sem polos no SPD $\implies$ **Marginalmente estável** (não BIBO-estável); polos repetidos sobre $j\omega$ $\implies$ **Instável**.

### Como Executar

```bash
# 1. Execução padrão (Modelo Oficial do Projeto 5 — Eq. 3 com Ap)
python Projeto5.py

# 2. Execução com comparativo entre o modelo oficial e as divergências analíticas
python Projeto5.py --comparar

# 3. Salvar gráficos em alta resolução na pasta images/ (sem abrir janela)
python Projeto5.py --comparar --salvar --no-show

# 4. Entrada genérica interativa para qualquer H(s)
python Projeto5.py --custom

# 5. Entrada genérica direta via linha de comando
python Projeto5.py --b 3.125 0 --a 0.0048 0.14792 7.40258 149.407075 772.245 112.5
```

---

## 3. Resultados Obtidos — Modelo Oficial Adotado (Eq. 3 com $A_p$)

Conforme deduzido e validado em [ParteEscritaProj5.md](ParteEscritaProj5.md), a Função de Transferência oficial do sistema de refrigeração criogênica por pulso de tubo é:

$$H(s) = \frac{3{,}125\, s}{0{,}0048\, s^5 + 0{,}14792\, s^4 + 7{,}40258\, s^3 + 149{,}407075\, s^2 + 772{,}245\, s + 112{,}5}$$

- **Entrada do programa:**
  - `b = [3.125, 0.0]` (grau $m = 1$)
  - `a = [0.0048, 0.14792, 7.40258, 149.407075, 772.245, 112.5]` (grau $n = 5$)

### 3.1 Zeros, Polos e Interpretação Física

| Singularidade | Coordenada no Plano $s$ ($\text{rad/s}$) | Região | Interpretação Física no Sistema |
| :---: | :---: | :---: | :--- |
| **$z_1$ (Zero)** | $0{,}0000$ | Origem | Ganho nulo em frequência zero ($H(0) = 0$): uma tensão contínua (DC) não gera oscilação sustentada de gás nem refrigeração — o compressor exige tensão alternada (AC). |
| **$p_1$ (Polo)** | $-0{,}1500$ | SPE | **Polo térmico dominante** exato do regenerador ($-H_r/C_{th} = -1{,}5/10$), com constante de tempo lenta $\tau = 1/0{,}15 \approx 6{,}67\ \text{s}$. Define a fronteira da RDC. |
| **$p_2, p_3$ (Polos)** | $-3{,}3349 \pm 35{,}2379j$ | SPE | Par complexo conjugado subamortecido associado à ressonância eletromecânica do pistão (próximo à frequência natural $\omega_n = \sqrt{K_p/M_p} \approx 35{,}36\ \text{rad/s}$), com decaimento exponencial estável. |
| **$p_4$ (Polo)** | $-7{,}6116$ | SPE | Modo real amortecido da dinâmica acústica do gás Hélio acoplada ao pistão. |
| **$p_5$ (Polo)** | $-16{,}3853$ | SPE | Modo real mais rápido da dinâmica acústica/viscosa do gás Hélio ($\tau \approx 0{,}061\ \text{s}$). |

### 3.2 Diagnóstico de Causalidade, Estabilidade e RDC

- **Causalidade:** como $m = 1 < n = 5$, $H(s)$ é **estritamente própria**, logo fisicamente realizável como sistema **causal**.
- **Região de Convergência (RDC / ROC):** sendo $\sigma_{\max} = \max_i \operatorname{Re}(p_i) = -0{,}1500$, a RDC do sistema causal é:
  $$\text{RDC}: \quad \operatorname{Re}(s) > -0{,}1500$$
- **Estabilidade BIBO:** todos os 5 polos situam-se estritamente no **Semiplano Esquerdo** ($\operatorname{Re}(p_i) < 0$), de modo que a RDC causal **contém o eixo imaginário $j\omega$** ($\operatorname{Re}(s) = 0$). Conclui-se que o sistema é **CAUSAL e ESTÁVEL (BIBO)**.

### 3.3 Saída do Terminal

```text
==============================================================================
 ANALISE NO DOMINIO DE LAPLACE (s) - Projeto 5 - Refrigerador por Pulso de Tubo (Modelo Oficial com Ap)
==============================================================================
 Numerador b (grau m = 1):   [3.125, 0.0]
 Denominador a (grau n = 5): [0.0048, 0.14792, 7.40258, 149.407075, 772.245, 112.5]

[1] ZEROS FINITOS (raizes do numerador B(s) = 0):
   z1 = 0.0000

[2] POLOS (raizes do denominador A(s) = 0):
   p1 = -0.1500                [SPE (Re < 0)]
   p2 = -3.3349 + 35.2379j     [SPE (Re < 0)]
   p3 = -3.3349 - 35.2379j     [SPE (Re < 0)]
   p4 = -7.6116                [SPE (Re < 0)]
   p5 = -16.3853               [SPE (Re < 0)]

[3] REGIAO DE CONVERGENCIA (RDC / ROC):
   RDC (sistema causal): Re(s) > -0.1500
   Inclui eixo imaginario jw (Re(s) = 0)? SIM

[4] CAUSALIDADE E ESTABILIDADE NO DOMINIO s:
   Classificacao: Estritamente proprio (m < n)
   Causalidade:   CAUSAL (fisicamente realizavel; grau do numerador menor que o denominador)
   Estabilidade:  ESTAVEL (BIBO)
   Justificativa: Todos os 5 polos estao estritamente no Semiplano Esquerdo (Re(p_i) < 0). A RDC causal (Re(s) > -0.1500) inclui o eixo imaginario jw (Re(s) = 0).
==============================================================================
```

### 3.4 Diagrama no Plano $s$

O gráfico abaixo apresenta, à esquerda, o plano $s$ completo com todos os 5 polos e o zero na origem e, à direita, a ampliação na vizinhança da origem evidenciando o polo térmico dominante $p_1 = -0{,}15$, o zero $z_1 = 0$ e a inclusão do eixo imaginário $j\omega$ dentro da RDC:

![Diagrama no Plano s — Projeto 5 (Modelo Oficial com Ap)](images/plano_s_proj5.png)

---

## 4. Comparativo Analítico no Plano $s$

Para ilustrar computacionalmente a nota técnica da Seção 2.1 de [ParteEscritaProj5.md](ParteEscritaProj5.md), a opção `--comparar` executa o mesmo motor de análise para três cenários:

| Cenário | Coeficientes do Denominador (`a`) | Polos Encontrados | RDC Causal | Estabilidade BIBO |
| :--- | :--- | :--- | :---: | :---: |
| **1. Oficial Adotado (Eq. 3 com $A_p$)** | `[0.0048, 0.14792, 7.40258, 149.407075, 772.245, 112.5]` | $-0{,}15$;\; $-7{,}61$;\; $-16{,}39$;\; $-3{,}33 \pm 35{,}24j$ | $\operatorname{Re}(s) > -0{,}15$ | **Estável** |
| **2. Referência Analítica (Eq. 3 sem $A_p$)** | `[0.0048, 0.14792, 18.80258, 227.117075, 15033.645, 2250.0]` | $-0{,}15$;\; $-3{,}36 \pm 35{,}17j$;\; $-11{,}97 \pm 48{,}58j$ | $\operatorname{Re}(s) > -0{,}15$ | **Estável** |
| **3. Enunciado s/ Correção ($c_3 = 0{,}924455$)** | `[0.0048, 0.14792, 0.924455, 227.117075, 15033.645, 2250.0]` | **$+22{,}27 \pm 34{,}85j$**;\; $-0{,}15$;\; $-37{,}60 \pm 20{,}32j$ | $\operatorname{Re}(s) > +22{,}27$ | **Instável** |

![Comparativo no Plano s — Modelo Oficial vs. Divergências Analíticas](images/plano_s_comparativo.png)

**Observação-chave:** confirma-se numericamente e graficamente que tanto o **modelo oficial com $A_p$** quanto a **referência analítica sem $A_p$** são **causais e estáveis com a mesma RDC $\operatorname{Re}(s) > -0{,}15$** — a diferença entre eles restringe-se aos coeficientes e aos modos internos do gás. A instabilidade no Cenário 3 ocorre exclusivamente em decorrência do erro de transcrição algébrica em $c_3$ no enunciado original.

---

## 5. Validação da Genericidade do Programa

Para assegurar que [Projeto5.py](Projeto5.py) atende à diretriz de modelagem unificada para qualquer $H(s)$ de ordem arbitrária, foram realizados testes adicionais via linha de comando cobrindo casos-limite clássicos de Sinais e Sistemas:

| Caso de Teste (CLI) | $H(s)$ | Classificação Obtida | RDC Causal | Estabilidade BIBO |
| :--- | :---: | :--- | :---: | :--- |
| `--b 1 2 --a 1 0 4` | $\frac{s + 2}{s^2 + 4}$ | Estritamente próprio ($m=1 < n=2$), Causal | $\operatorname{Re}(s) > 0$ | **Marginalmente estável** (polos simples em $\pm 2j$, não BIBO-estável) |
| `--b 1 0 0 --a 1 2` | $\frac{s^2}{s + 2}$ | Impróprio ($m=2 > n=1$), **Não causal** | Não aplicável como LTI causal | **Instável** (sistema impróprio) |

Todos os casos foram classificados corretamente pelo script, validando a robustez da ferramenta para qualquer função de transferência racional.
