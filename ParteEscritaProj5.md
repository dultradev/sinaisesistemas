# Projeto 5 — Parte I: Desenvolvimento Escrito

# Sistema de Refrigeração Criogênica por Pulso de Tubo para Sensores de Satélites Quantum

> **Grupo:** Leonardo Magalhães, Marcos Paulo, Rafael Guerra, Rian Dultra e Vinicius Fernandes  
> **Professor:** Artur Passos Dias Lima  
> **Disciplina:** Sinais e Sistemas  
> **Referência:** [Proj5.md](Proj5.md)

---

## 1. Introdução e Descrição do Sistema

Sensores quânticos embarcados em satélites precisam operar em temperaturas criogênicas (próximas ao zero absoluto) para minimizar o ruído térmico. Como compressores mecânicos convencionais introduzem vibrações espúrias que comprometem a precisão das medições, utiliza-se um **refrigerador criogênico por pulso de tubo (*Pulse Tube Cryocooler*)**, no qual não há partes mecânicas móveis na extremidade fria.

O sistema completo é modelado pelo acoplamento de **três subsistemas físicos** que totalizam **5ª ordem** ($2 + 2 + 1 = 5$):

1. **Compressor Linear Eletrodinâmico (2ª ordem):** pistão acionado por bobina móvel sujeito a dinâmica massa-mola-amortecedor, convertendo a tensão elétrica alternada de entrada $v_c(t)$ em força mecânica e deslocamento.
2. **Coluna de Gás Hélio no Tubo (2ª ordem):** fluido compressível com inércia acústica e resistência viscosa, acoplado bidirecionalmente ao pistão (o pistão desloca gás e a pressão acústica reage sobre a face do pistão).
3. **Regenerador Térmico Poroso (1ª ordem):** malha porosa cuja dinâmica térmica relaciona o fluxo acústico de gás $v_f(t)$ à temperatura na extremidade fria $T_f(t)$, em cascata (sem realimentação sobre os estágios anteriores).

```mermaid
flowchart LR
    U["Entrada: v_c(t)"] --> B1["Compressor Linear (2ª ordem)"]
    B1 -- "Vazão A_p·v_p(t)" --> B2["Coluna de Hélio (2ª ordem)"]
    B2 -- "Reação -A_p·p_t(t)" --> B1
    B2 -- "Fluxo v_f(t)" --> B3["Regenerador Térmico (1ª ordem)"]
    B3 --> Y["Saída: T_f(t)"]
```

### 1.1 Variáveis do Sistema

| Variável | Classificação | Significado Físico | Unidade (SI) |
| :---: | :---: | :--- | :---: |
| $v_c(t)$ | **Entrada** | Tensão alternada aplicada na bobina do compressor | $\text{V}$ |
| $x_p(t)$ | Estado 1 | Posição (deslocamento) do pistão | $\text{m}$ |
| $v_p(t)$ | Estado 2 | Velocidade linear do pistão | $\text{m/s}$ |
| $p_t(t)$ | Estado 3 | Pressão acústica do gás Hélio no tubo | $\text{Pa}$ ($\text{N/m}^2$) |
| $v_f(t)$ | Estado 4 | Velocidade volumétrica (vazão volumétrica) do gás | $\text{m}^3/\text{s}$ |
| $T_f(t)$ | Estado 5 (**Saída**) | Temperatura na extremidade fria do sensor | $\text{K}$ |

### 1.2 Parâmetros Físicos Adotados

| Subsistema | Parâmetro | Valor | Unidade | Descrição |
| :--- | :---: | :---: | :---: | :--- |
| **Compressor** | $M_p$ | $1{,}2$ | $\text{kg}$ | Massa do pistão |
| | $B_p$ | $8$ | $\text{Ns/m}$ | Coeficiente de amortecimento viscoso |
| | $K_p$ | $1500$ | $\text{N/m}$ | Constante elástica da mola |
| | $A_p$ | $0{,}05$ | $\text{m}^2$ | Área efetiva da face do pistão |
| | $K_e$ | $5$ | $\text{N/V}$ | Constante de acoplamento eletromecânico |
| **Gás Hélio** | $L_f$ | $0{,}5$ | $\text{kg/m}^4$ | Inertância acústica da coluna de gás |
| | $R_f$ | $12$ | $\text{Ns/m}^5$ | Resistência viscosa acústica |
| | $C_f$ | $8{,}0 \times 10^{-4}$ | $\text{m}^5/\text{N}$ | Compliância (compressibilidade) do gás |
| **Regenerador** | $C_{th}$ | $10$ | $\text{J/K}$ | Capacitância térmica da extremidade fria |
| | $H_r$ | $1{,}5$ | $\text{W/K}$ | Condutância térmica de perdas |
| | $K_{term}$ | $250$ | $\text{K/(m}^3\text{/s)}$* | Ganho de acoplamento entálpico fluxo–calor |

*\*Ver nota dimensional na Seção 2.1.*

---

## 2. Equações Fundamentais do Modelo e Análise de Consistência

As leis físicas que governam os três subsistemas são expressas exatamente pelo conjunto de cinco equações diferenciais acopladas de primeira ordem fornecidas em [Proj5.md](Proj5.md), **adotando-se a Equação (3) com o termo $A_p p_t(t)$ conforme alinhamento e validação junto ao professor**:

- **Equação (1) — Dinâmica Eletromecânica do Pistão (2ª Lei de Newton):**
  $$M_p\frac{dv_p(t)}{dt} + B_p v_p(t) + K_p x_p(t) = K_e v_c(t) - A_p p_t(t) \tag{1}$$

- **Equação (2) — Definição Cinemática da Velocidade do Pistão:**
  $$\frac{dx_p(t)}{dt} = v_p(t) \tag{2}$$

- **Equação (3) — Acústica do Gás (Inércia Fluida — Modelo Oficial Adotado com $A_p$):**
  $$L_f\frac{dv_f(t)}{dt} + R_f v_f(t) = A_p p_t(t) \tag{3}$$

- **Equação (4) — Acústica do Gás (Compressibilidade / Conservação de Massa):**
  $$C_f\frac{dp_t(t)}{dt} = A_p v_p(t) - v_f(t) \tag{4}$$

- **Equação (5) — Transferência de Calor no Regenerador (Balanço Térmico):**
  $$C_{th}\frac{dT_f(t)}{dt} + H_r T_f(t) = K_{term} v_f(t) \tag{5}$$

### 2.1 Nota Técnica sobre Alinhamento do Modelo e Divergências Analíticas no Enunciado

Em consonância com a observação presente no enunciado (*"Obs: possíveis inconsistências na EDO e constantes podem ocorrer"*) e conforme alinhamento com o professor, registram-se os seguintes pontos técnicos:

1. **Adoção oficial da Equação (3) com $A_p p_t(t)$ e demonstração da divergência analítica:**
   - **Modelo adotado na modelagem final (validado pelo professor):** mantém-se a Equação (3) exatamente como enunciada em [Proj5.md](Proj5.md), isto é, $L_f\frac{dv_f}{dt} + R_f v_f = A_p p_t$. Deduções rigorosas a partir dessa equação produzem fatores explícitos de $A_p$ em $c_3, c_2, c_1, c_0$ e $A_p^2$ em $d_1$, divergindo das constantes analíticas impressas no enunciado.
   - **Origem da divergência (modelo alternativo sem $A_p$):** verifica-se analiticamente que as constantes $c_5, c_4, c_2, c_1, c_0$ e $d_1$ listadas em [Proj5.md](Proj5.md) correspondem à formulação sem o fator $A_p$ na Equação (3) ($L_f\dot{v}_f + R_f v_f = p_t$). Esse modelo sem $A_p$ é citado apenas para **demonstrar a divergência analítica** entre as Equações Fundamentais e a seção de constantes do enunciado.
   - **Invariância da estabilidade e da RDC:** ressalta-se que **ambos os modelos** (com $A_p$ e sem $A_p$, quando deduzidos corretamente) são **causais e estáveis (BIBO)**, apresentando exatamente a mesma Região de Convergência $\operatorname{Re}(s) > -0{,}15$ (governada pelo polo térmico dominante $p_1 = -H_r/C_{th} = -0{,}15$). A escolha altera os coeficientes numéricos e a distribuição dos polos internos do gás, mas **não altera a estabilidade do sistema**.

2. **Inconsistência algébrica em $c_3$ no enunciado:**
   Na seção de constantes de [Proj5.md](Proj5.md), a expressão impressa para $c_3$ contém ainda um erro de transcrição algébrica (termos extras em $H_r$ e omissão de termos em $C_{th}$), o que derrubaria $c_3$ para $0{,}924455$ e deslocaria artificialmente dois polos para o semiplano direito (falsa instabilidade). A dedução passo a passo na Seção 3 elimina esse erro.

3. **Unidade de $K_{term}$ na Equação (5):**
   O lado esquerdo da Equação (5) possui dimensão de potência térmica em Watts ($\text{W}$). Para homogeneidade dimensional com $v_f$ em $\text{m}^3/\text{s}$, a unidade coerente de $K_{term}$ é $\text{W/(m}^3\text{/s)}$ (ou $\text{J/m}^3$), em vez de $\text{K/(m}^3\text{/s)}$ como listado no enunciado. Essa observação não altera os cálculos algébricos nem os valores numéricos.

---

## 3. Dedução Literal Passo a Passo da EDO

O objetivo é eliminar sistematicamente as quatro variáveis de estado intermediárias ($x_p, v_p, p_t, v_f$) a partir das Equações (1)–(5), obtendo uma única Equação Diferencial Ordinária linear relacionando a entrada $v_c(t)$ à saída $T_f(t)$.

Para manter a álgebra enxuta e sem frações intermediárias, aplica-se a estratégia **"de trás para frente"** (da saída $T_f$ até a entrada $v_c$), explorando o fato de que $T_f(t)$ aparece exclusivamente na Equação (5) (acoplamento em cascata).

---

### Passo 1 — Isolar o fluxo acústico $v_f(t)$ em função de $T_f(t)$ (Equação 5)

A partir da Equação (5):

$$C_{th}\frac{dT_f(t)}{dt} + H_r T_f(t) = K_{term} v_f(t)$$

Isolando $v_f(t)$:

$$v_f(t) = \frac{1}{K_{term}}\left(C_{th}\frac{dT_f(t)}{dt} + H_r T_f(t)\right) \tag{6}$$

Pela linearidade do operador derivada, qualquer derivada de ordem $k$ de $v_f(t)$ relaciona-se com $T_f(t)$ por:

$$\frac{d^k v_f(t)}{dt^k} = \frac{1}{K_{term}}\left(C_{th}\frac{d^{k+1} T_f(t)}{dt^{k+1}} + H_r\frac{d^k T_f(t)}{dt^k}\right) \tag{6a}$$

> *Estratégia:* Reservamos a Equação (6) para o **Passo 6**. Primeiro deduziremos a EDO intermediária de 4ª ordem relacionando $v_f(t)$ a $v_c(t)$, reduzindo drasticamente o volume algébrico.

---

### Passo 2 — Expressar o termo de pressão $A_p p_t(t)$ em função de $v_f(t)$ (Equação 3)

Da Equação (3) adotada, o produto $A_p p_t(t)$ já está isolado diretamente em termos de $v_f(t)$ e sua derivada primeira:

$$A_p p_t(t) = L_f\frac{dv_f(t)}{dt} + R_f v_f(t) \tag{7}$$

Derivando ambos os lados de (7) em relação ao tempo $t$ (lembrando que $A_p$ é constante), obtemos diretamente $A_p\frac{dp_t(t)}{dt}$:

$$A_p\frac{dp_t(t)}{dt} = L_f\frac{d^2 v_f(t)}{dt^2} + R_f\frac{dv_f(t)}{dt} \tag{8}$$

---

### Passo 3 — Expressar $A_p^2 v_p(t)$ em função de $v_f(t)$ (Equação 4)

A partir da Equação (4):

$$C_f\frac{dp_t(t)}{dt} = A_p v_p(t) - v_f(t) \quad\Longrightarrow\quad A_p v_p(t) = v_f(t) + C_f\frac{dp_t(t)}{dt}$$

Multiplicando ambos os lados por $A_p$ para substituir diretamente a Equação (8) sem introduzir frações:

$$A_p^2 v_p(t) = A_p v_f(t) + C_f\left(A_p\frac{dp_t(t)}{dt}\right)$$

Substituindo (8):

$$A_p^2 v_p(t) = A_p v_f(t) + C_f\left(L_f\frac{d^2 v_f(t)}{dt^2} + R_f\frac{dv_f(t)}{dt}\right)$$

Ordenando da maior para a menor derivada de $v_f(t)$:

$$A_p^2 v_p(t) = L_f C_f\frac{d^2 v_f(t)}{dt^2} + R_f C_f\frac{dv_f(t)}{dt} + A_p v_f(t) \tag{9}$$

Calculamos desde já a primeira e a segunda derivadas temporais de $A_p^2 v_p(t)$:

$$\frac{d(A_p^2 v_p)}{dt} = L_f C_f\frac{d^3 v_f(t)}{dt^3} + R_f C_f\frac{d^2 v_f(t)}{dt^2} + A_p\frac{dv_f(t)}{dt} \tag{9a}$$

$$\frac{d^2(A_p^2 v_p)}{dt^2} = L_f C_f\frac{d^4 v_f(t)}{dt^4} + R_f C_f\frac{d^3 v_f(t)}{dt^3} + A_p\frac{d^2 v_f(t)}{dt^2} \tag{9b}$$

---

### Passo 4 — Eliminar a posição do pistão $x_p(t)$ (Equações 1 e 2)

A Equação (1) contém simultaneamente $v_p(t)$ e $x_p(t)$:

$$M_p\frac{dv_p(t)}{dt} + B_p v_p(t) + K_p x_p(t) = K_e v_c(t) - A_p p_t(t)$$

Derivando todos os termos em relação ao tempo $t$:

$$M_p\frac{d^2 v_p(t)}{dt^2} + B_p\frac{dv_p(t)}{dt} + K_p\frac{dx_p(t)}{dt} = K_e\frac{dv_c(t)}{dt} - A_p\frac{dp_t(t)}{dt}$$

Substituindo a relação cinemática $\frac{dx_p(t)}{dt} = v_p(t)$ da Equação (2) e passando o termo de pressão para o membro esquerdo:

$$M_p\frac{d^2 v_p(t)}{dt^2} + B_p\frac{dv_p(t)}{dt} + K_p v_p(t) + A_p\frac{dp_t(t)}{dt} = K_e\frac{dv_c(t)}{dt} \tag{10}$$

> *Observação:* É exatamente nesta derivação que surge o termo $\frac{dv_c(t)}{dt}$ no lado direito da EDO final (que originará o zero na origem em $H(s)$).

---

### Passo 5 — Combinar o subsistema eletromecânico e acústico (EDO de 4ª ordem em $v_f$)

Multiplicamos ambos os membros da Equação (10) pela constante $A_p^2$ para fazer aparecer diretamente o termo agrupado $A_p^2 v_p(t)$:

$$M_p\frac{d^2(A_p^2 v_p)}{dt^2} + B_p\frac{d(A_p^2 v_p)}{dt} + K_p(A_p^2 v_p) + A_p^2\left(A_p\frac{dp_t(t)}{dt}\right) = K_e A_p^2\frac{dv_c(t)}{dt} \tag{11}$$

Substituímos (9b), (9a), (9) e (8) em cada parcela do lado esquerdo de (11):

1. **Parcela inercial do pistão ($M_p$):**
   $$M_p\frac{d^2(A_p^2 v_p)}{dt^2} = M_p L_f C_f\frac{d^4 v_f}{dt^4} + M_p R_f C_f\frac{d^3 v_f}{dt^3} + M_p A_p\frac{d^2 v_f}{dt^2}$$

2. **Parcela de amortecimento do pistão ($B_p$):**
   $$B_p\frac{d(A_p^2 v_p)}{dt} = B_p L_f C_f\frac{d^3 v_f}{dt^3} + B_p R_f C_f\frac{d^2 v_f}{dt^2} + B_p A_p\frac{dv_f}{dt}$$

3. **Parcela elástica da mola ($K_p$):**
   $$K_p(A_p^2 v_p) = K_p L_f C_f\frac{d^2 v_f}{dt^2} + K_p R_f C_f\frac{dv_f}{dt} + K_p A_p v_f$$

4. **Parcela de acoplamento de reação do gás ($A_p^2$):**
   $$A_p^2\left(A_p\frac{dp_t}{dt}\right) = A_p^2 L_f\frac{d^2 v_f}{dt^2} + A_p^2 R_f\frac{dv_f}{dt}$$

Somando as quatro parcelas e agrupando os coeficientes por ordem de derivada de $v_f(t)$, obtemos a **EDO intermediária de 4ª ordem**:

$$q_4\frac{d^4 v_f(t)}{dt^4} + q_3\frac{d^3 v_f(t)}{dt^3} + q_2\frac{d^2 v_f(t)}{dt^2} + q_1\frac{dv_f(t)}{dt} + q_0 v_f(t) = K_e A_p^2\frac{dv_c(t)}{dt} \tag{12}$$

onde os coeficientes literais intermediários $q_4, q_3, q_2, q_1, q_0$ são:

$$\begin{aligned}
q_4 &= M_p L_f C_f \\
q_3 &= M_p R_f C_f + B_p L_f C_f \\
q_2 &= M_p A_p + K_p L_f C_f + B_p R_f C_f + A_p^2 L_f \\
q_1 &= B_p A_p + K_p R_f C_f + A_p^2 R_f \\
q_0 &= K_p A_p
\end{aligned} \tag{13}$$

---

### Passo 6 — Acoplar a dinâmica térmica do regenerador (EDO de 5ª ordem em $T_f$)

Substituímos a relação (6a) para cada derivada $\frac{d^k v_f}{dt^k}$ ($k = 0, 1, 2, 3, 4$) na Equação (12) e multiplicamos ambos os lados por $K_{term}$:

$$\begin{aligned}
&q_4\left(C_{th}\frac{d^5 T_f}{dt^5} + H_r\frac{d^4 T_f}{dt^4}\right)
+ q_3\left(C_{th}\frac{d^4 T_f}{dt^4} + H_r\frac{d^3 T_f}{dt^3}\right)
+ q_2\left(C_{th}\frac{d^3 T_f}{dt^3} + H_r\frac{d^2 T_f}{dt^2}\right) \\
&+ q_1\left(C_{th}\frac{d^2 T_f}{dt^2} + H_r\frac{dT_f}{dt}\right)
+ q_0\left(C_{th}\frac{dT_f}{dt} + H_r T_f\right)
= K_e A_p^2 K_{term}\frac{dv_c(t)}{dt}
\end{aligned}$$

Reagrupando os termos por ordem de derivada de $T_f(t)$ (de 5ª ordem até ordem 0), chegamos à **EDO literal final de 5ª ordem** que rege o sistema:

$$c_5\frac{d^5 T_f(t)}{dt^5} + c_4\frac{d^4 T_f(t)}{dt^4} + c_3\frac{d^3 T_f(t)}{dt^3} + c_2\frac{d^2 T_f(t)}{dt^2} + c_1\frac{dT_f(t)}{dt} + c_0 T_f(t) = d_1\frac{dv_c(t)}{dt} \tag{14}$$

#### Tabela Resumo das Constantes Literais Deduzidas (Modelo com $A_p$)

Substituindo os valores de $q_4 \dots q_0$ de (13) em $c_k = q_k H_r + q_{k-1} C_{th}$ (com $q_5 = 0$ e $q_{-1} = 0$), obtemos todas as constantes literais de forma fechada:

$$\begin{aligned}
c_5 &= q_4 C_{th} = M_p L_f C_f C_{th} \\[6pt]
c_4 &= q_4 H_r + q_3 C_{th} = M_p L_f C_f H_r + \left(M_p R_f C_f + B_p L_f C_f\right) C_{th} \\[6pt]
c_3 &= q_3 H_r + q_2 C_{th} = \left(M_p R_f C_f + B_p L_f C_f\right) H_r + \left(M_p A_p + K_p L_f C_f + B_p R_f C_f + A_p^2 L_f\right) C_{th} \\[6pt]
c_2 &= q_2 H_r + q_1 C_{th} = \left(M_p A_p + K_p L_f C_f + B_p R_f C_f + A_p^2 L_f\right) H_r + \left(B_p A_p + K_p R_f C_f + A_p^2 R_f\right) C_{th} \\[6pt]
c_1 &= q_1 H_r + q_0 C_{th} = \left(B_p A_p + K_p R_f C_f + A_p^2 R_f\right) H_r + K_p A_p C_{th} \\[6pt]
c_0 &= q_0 H_r = K_p A_p H_r \\[6pt]
d_1 &= K_e A_p^2 K_{term}
\end{aligned} \tag{15}$$

---

## 4. Função de Transferência $H(s)$ no Domínio de Laplace

### Passo 7 — Transformação para o Domínio de Laplace (Condições Iniciais Nulas)

Seguindo a diretriz estabelecida no enunciado, aplica-se a **Transformada de Laplace unilateral** assumindo **condições iniciais nulas** (sistema inicialmente em repouso):

$$\mathcal{L}\left\{\frac{d^m y(t)}{dt^m}\right\} = s^m Y(s)$$

Aplicando a propriedade de linearidade e derivação no tempo a cada termo da EDO (14):

$$\mathcal{L}\left\{c_5\frac{d^5 T_f}{dt^5} + c_4\frac{d^4 T_f}{dt^4} + c_3\frac{d^3 T_f}{dt^3} + c_2\frac{d^2 T_f}{dt^2} + c_1\frac{dT_f}{dt} + c_0 T_f\right\} = \mathcal{L}\left\{d_1\frac{dv_c}{dt}\right\}$$

Resultando na equação algébrica no domínio $s$:

$$c_5 s^5 T_f(s) + c_4 s^4 T_f(s) + c_3 s^3 T_f(s) + c_2 s^2 T_f(s) + c_1 s T_f(s) + c_0 T_f(s) = d_1 s V_c(s)$$

Colocando a variável de saída $T_f(s)$ em evidência no membro esquerdo:

$$\left(c_5 s^5 + c_4 s^4 + c_3 s^3 + c_2 s^2 + c_1 s + c_0\right) T_f(s) = d_1 s V_c(s)$$

Isolando a razão entre a saída $T_f(s)$ e a entrada $V_c(s)$, obtemos a **Função de Transferência literal $H(s)$**:

$$H(s) = \frac{T_f(s)}{V_c(s)} = \frac{d_1 s}{c_5 s^5 + c_4 s^4 + c_3 s^3 + c_2 s^2 + c_1 s + c_0} \tag{16}$$

Escrevendo no formato polinomial unificado e homogêneo especificado pela diretriz do projeto ($m = 1$, $n = 5$):

$$H(s) = \frac{\sum_{j=0}^{1} b_j s^j}{\sum_{i=0}^{5} a_i s^i} = \frac{b_1 s + b_0}{a_5 s^5 + a_4 s^4 + a_3 s^3 + a_2 s^2 + a_1 s + a_0}$$

com a correspondência direta:

$$b_1 = d_1, \quad b_0 = 0, \qquad a_i = c_i \quad (i = 0, 1, 2, 3, 4, 5)$$

### 4.1 Verificação Independente pela Forma Fatorada em Cascata

Como prova real da dedução temporal, aplicando a Transformada de Laplace diretamente às Equações (1)–(5) com condições iniciais nulas, temos:

- Do bloco térmico (Eq. 5):
  $$H_2(s) = \frac{T_f(s)}{V_f(s)} = \frac{K_{term}}{C_{th} s + H_r}$$
- Do bloco eletromecânico-acústico acoplado (Eqs. 1–4, com $A_p$ na Eq. 3):
  $$H_1(s) = \frac{V_f(s)}{V_c(s)} = \frac{K_e A_p^2 s}{\left(M_p s^2 + B_p s + K_p\right)\left(L_f C_f s^2 + R_f C_f s + A_p\right) + A_p^2 s\left(L_f s + R_f\right)}$$

Multiplicando os dois blocos em cascata:

$$H(s) = H_1(s) \cdot H_2(s) = \frac{K_e A_p^2 K_{term}\, s}{\left(C_{th} s + H_r\right)\left[\left(M_p s^2 + B_p s + K_p\right)\left(L_f C_f s^2 + R_f C_f s + A_p\right) + A_p^2 s\left(L_f s + R_f\right)\right]} \tag{17}$$

Expandindo o denominador de (17), recuperam-se exatamente todos os coeficientes $c_5, c_4, c_3, c_2, c_1, c_0$ e o numerador $d_1 s$ obtidos em (15)–(16). Além disso, a forma fatorada evidencia imediatamente duas propriedades físicas fundamentais do sistema:
- **Zero na origem ($z_1 = 0$):** devido ao fator $s$ no numerador, uma entrada constante (DC, $s = 0$) produz ganho nulo ($H(0) = 0$) — o compressor só gera fluxo oscilatório e refrigeração com tensão alternada (AC).
- **Polo térmico real exato:** o fator $(C_{th} s + H_r)$ no denominador garante um polo real dominante em $p_1 = -\frac{H_r}{C_{th}} = -0{,}15$, definindo a Região de Convergência causal $\operatorname{Re}(s) > -0{,}15$.

---

## 5. Cálculo Numérico dos Coeficientes (Entrada para a Parte II)

Substituindo os 11 parâmetros físicos adotados na Seção 1.2:

### 5.1 Produtos Auxiliares

$$\begin{aligned}
L_f C_f &= 0{,}5 \times 8{,}0\times 10^{-4} = 4{,}0\times 10^{-4} = 0{,}0004 \\
R_f C_f &= 12 \times 8{,}0\times 10^{-4} = 9{,}6\times 10^{-3} = 0{,}0096 \\
A_p^2 &= (0{,}05)^2 = 0{,}0025 \\
A_p^2 L_f &= 0{,}0025 \times 0{,}5 = 0{,}00125 \\
A_p^2 R_f &= 0{,}0025 \times 12 = 0{,}03 \\
M_p A_p &= 1{,}2 \times 0{,}05 = 0{,}06, \qquad B_p A_p = 8 \times 0{,}05 = 0{,}4, \qquad K_p A_p = 1500 \times 0{,}05 = 75
\end{aligned}$$

### 5.2 Coeficientes Intermediários ($q_4 \dots q_0$)

$$\begin{aligned}
q_4 &= M_p L_f C_f = 1{,}2 \times 0{,}0004 = 0{,}00048 \\
q_3 &= M_p R_f C_f + B_p L_f C_f = (1{,}2 \times 0{,}0096) + (8 \times 0{,}0004) = 0{,}01152 + 0{,}0032 = 0{,}01472 \\
q_2 &= M_p A_p + K_p L_f C_f + B_p R_f C_f + A_p^2 L_f = 0{,}06 + 0{,}6 + 0{,}0768 + 0{,}00125 = 0{,}73805 \\
q_1 &= B_p A_p + K_p R_f C_f + A_p^2 R_f = 0{,}4 + 14{,}4 + 0{,}03 = 14{,}83 \\
q_0 &= K_p A_p = 75
\end{aligned}$$

### 5.3 Coeficientes Finais da EDO e de $H(s)$

$$\begin{aligned}
c_5 &= q_4 C_{th} = 0{,}00048 \times 10 = \mathbf{0{,}0048} \\
c_4 &= q_4 H_r + q_3 C_{th} = (0{,}00048 \times 1{,}5) + (0{,}01472 \times 10) = 0{,}00072 + 0{,}1472 = \mathbf{0{,}14792} \\
c_3 &= q_3 H_r + q_2 C_{th} = (0{,}01472 \times 1{,}5) + (0{,}73805 \times 10) = 0{,}02208 + 7{,}3805 = \mathbf{7{,}40258} \\
c_2 &= q_2 H_r + q_1 C_{th} = (0{,}73805 \times 1{,}5) + (14{,}83 \times 10) = 1{,}107075 + 148{,}3 = \mathbf{149{,}407075} \\
c_1 &= q_1 H_r + q_0 C_{th} = (14{,}83 \times 1{,}5) + (75 \times 10) = 22{,}245 + 750 = \mathbf{772{,}245} \\
c_0 &= q_0 H_r = 75 \times 1{,}5 = \mathbf{112{,}5} \\
d_1 &= K_e A_p^2 K_{term} = 5 \times 0{,}0025 \times 250 = \mathbf{3{,}125}
\end{aligned}$$

### 5.4 Função de Transferência Numérica Final

$$H(s) = \frac{3{,}125\, s}{0{,}0048\, s^5 + 0{,}14792\, s^4 + 7{,}40258\, s^3 + 149{,}407075\, s^2 + 772{,}245\, s + 112{,}5}$$

De forma equivalente (normalizando pelo coeficiente líder $c_5 = 0{,}0048$, forma mônica):

$$H(s) \approx \frac{651{,}042\, s}{s^5 + 30{,}817\, s^4 + 1542{,}204\, s^3 + 31126{,}474\, s^2 + 160884{,}375\, s + 23437{,}5}$$

### 5.5 Vetores de Entrada para o Programa da Parte II e Comparativo Analítico

Em ordem decrescente de potências de $s$ (padrão `numpy.roots` / `scipy.signal`):

| Modelo | Numerador (`b`) | Denominador (`a`) | RDC Causal e Estabilidade |
| :--- | :--- | :--- | :--- |
| **Oficial Adotado (Eq. 3 com $A_p$)** | `[3.125, 0.0]` | `[0.0048, 0.14792, 7.40258, 149.407075, 772.245, 112.5]` | $\operatorname{Re}(s) > -0{,}15$ · **Causal e Estável** |
| *Referência analítica (Eq. 3 sem $A_p$)* | `[62.5, 0.0]` | `[0.0048, 0.14792, 18.80258, 227.117075, 15033.645, 2250.0]` | $\operatorname{Re}(s) > -0{,}15$ · **Causal e Estável** |

> **Conclusão comparativa:** A escolha do modelo com $A_p$ (validado pelo professor) altera os coeficientes numéricos ($c_3, c_2, c_1, c_0$ e $d_1$), mas preserva integralmente a causalidade, a estabilidade BIBO e a Região de Convergência $\operatorname{Re}(s) > -0{,}15$.
