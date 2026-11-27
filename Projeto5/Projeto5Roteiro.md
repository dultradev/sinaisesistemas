## Projeto 5 - Sistema de Refrigeração Criogênica por Pulso de Tubo para Sensores de Satélites Quantum

> **Grupo:** Leonardo Magalhães, Marcos Paulo, Rafael Guerra, Rian Dultra e Vinicius Fernandes  
> **Professor:** Artur Passos Dias Lima  
> **Disciplina:** Sinais e Sistemas  


---

## 1. Introdução e Descrição do Sistema

Sensores quânticos embarcados em satélites (como magnetômetros supercondutores ou detectores infravermelhos de altíssima precisão) precisam operar em temperaturas criogênicas (próximas ao zero absoluto) para minimizar o ruído térmico. Como compressores mecânicos convencionais introduzem vibrações que comprometem a precisão das medições, utiliza-se um **refrigerador criogênico por pulso de tubo (*Pulse Tube Cryocooler*)**, no qual não há partes mecânicas móveis na extremidade fria.

1. **Compressor Linear Eletrodinâmico (2ª ordem):** pistão acionado por bobina móvel sujeito a dinâmica massa-mola-amortecedor, convertendo a tensão elétrica alternada de entrada $v_c(t)$ em força mecânica e deslocamento.
2. **Coluna de Gás Hélio no Tubo (2ª ordem):** fluido compressível com inércia acústica e resistência viscosa, acoplado bidirecionalmente ao pistão (o pistão desloca gás e a pressão acústica reage sobre a face do pistão).
3. **Regenerador Térmico Poroso (1ª ordem):** malha porosa cuja dinâmica térmica relaciona o fluxo acústico de gás $v_f(t)$ à temperatura na extremidade fria $T_f(t)$, em cascata (sem realimentação sobre os estágios anteriores).

```mermaid
flowchart LR
    U["Entrada: Tensão elétrica v_c(t)"] --> B1["1. Compressor Linear (2ª ordem) - Eletromecânico"]
    B1 -- "Pistão empurra o gás (A_p · v_p)" --> B2["2. Coluna de Hélio (2ª ordem) - Acústico/Fluido"]
    B2 -- "Pressão empurra pistão de volta (-A_p · p_t)" --> B1
    B2 -- "Fluxo acústico v_f(t)" --> B3["3. Regenerador (1ª ordem) - Térmico"]
    B3 --> Y["Saída: Temperatura fria T_f(t)"]
```

Você pode enxergar o sistema de refrigeração crônica como **3 blocos físicos ligados em série** (com uma interação de vai-e-volta entre os dois primeiros):

> **Por que a EDO final é de 5ª ordem?**  
> Porque o sistema tem **5 elementos armazenadores de energia** (5 variáveis de estado):
> - **2ª ordem** no compressor mecânico (inércia da massa $M_p$ + elasticidade da mola $K_p$);
> - **2ª ordem** no gás Hélio (inércia acústica do fluxo $L_f$ + compressibilidade do gás $C_f$);
> - **1ª ordem** no regenerador térmico (capacitância térmica $C_{th}$).
> 
> Somando as ordens: $2 + 2 + 1 = \mathbf{5}$.

---

## 2. Traduzindo as Variáveis e os Parâmetros

Uma grande fonte de confusão no enunciado é o número de símbolos (são 1 entrada, 5 variáveis de estado e 11 constantes). A tabela abaixo serve como "dicionário" rápido:

### Sinais (funções do tempo $t$)

| Símbolo | Papel | Significado físico | Unidade típica |
| :---: | :---: | :--- | :---: |
| $v_c(t)$ | **Entrada** | Tensão elétrica alternada aplicada na bobina do compressor | $\text{V}$ |
| $x_p(t)$ | Estado 1 | Deslocamento (posição) do pistão | $\text{m}$ |
| $v_p(t)$ | Estado 2 | Velocidade linear do pistão ($\dot{x}_p$) | $\text{m/s}$ |
| $p_t(t)$ | Estado 3 | Pressão acústica do gás Hélio no tubo | $\text{Pa}$ ($\text{N/m}^2$) |
| $v_f(t)$ | Estado 4 | **Vazão volumétrica** (no enunciado: "velocidade do volume de gás") | $\text{m}^3/\text{s}$ |
| $T_f(t)$ | Estado 5 (**Saída**) | Variação de temperatura na extremidade fria do sensor | $\text{K}$ |

> **Atenção ao termo "$v_f(t)$ (velocidade do volume de gás)":**  
> Em acústica, *volume velocity* (velocidade volumétrica) **não** é medida em $\text{m/s}$, e sim em **$\text{m}^3/\text{s}$** (volume de gás que atravessa uma seção por segundo, ou seja, vazão volumétrica). Por isso, na Equação 4, ela se compara diretamente com $A_p v_p$ ($\text{m}^2 \cdot \text{m/s} = \text{m}^3/\text{s}$).

### Parâmetros Constantes

| Bloco | Símbolo | Valor no enunciado | Significado físico intuitivo |
| :--- | :---: | :---: | :--- |
| **Compressor** | $M_p$ | $1{,}2\ \text{kg}$ | Massa do pistão móvel |
| | $B_p$ | $8\ \text{Ns/m}$ | Amortecimento viscoso (atrito mecânico) |
| | $K_p$ | $1500\ \text{N/m}$ | Rigidez da mola que centraliza o pistão |
| | $K_e$ | $5\ \text{N/V}$ | Ganho eletromecânico (quantos Newtons a bobina gera por Volt) |
| | $A_p$ | $0{,}05\ \text{m}^2$ | Área da face do pistão em contato com o gás Hélio |
| **Gás Hélio** | $L_f$ | $0{,}5\ \text{kg/m}^4$ | Inertância acústica (dificuldade de acelerar a coluna de gás) |
| | $R_f$ | $12\ \text{Ns/m}^5$ | Resistência acústica (perda de pressão por atrito do gás no tubo) |
| | $C_f$ | $8{,}0 \times 10^{-4}\ \text{m}^5/\text{N}$ | Compliância/compressibilidade (quanto o gás "cede" ao ser comprimido) |
| **Regenerador** | $C_{th}$ | $10\ \text{J/K}$ | Capacitância térmica (energia necessária para variar $1\ \text{K}$) |
| | $H_r$ | $1{,}5\ \text{W/K}$ | Condutância térmica de perdas (troca de calor com o ambiente/parede) |
| | $K_{term}$ | $250\ \text{K/(m}^3\text{/s)}$* | Fator de acoplamento entálpico entre vazão de gás e efeito térmico |

*\*Ver observação sobre análise dimensional na Seção 5.*

---

## 3. Entendendo as 5 Equações Fundamentais

Antes de fazer qualquer álgebra, entenda o que cada equação do enunciado significa fisicamente:

1. **Dinâmica Eletromecânica do Pistão (2ª Lei de Newton — balanço de forças):**
   $$M_p\frac{dv_p(t)}{dt} + B_p v_p(t) + K_p x_p(t) = K_e v_c(t) - A_p p_t(t)$$
   - *Leitura física:* A força eletromagnética do motor ($K_e v_c$) empurra o pistão, mas a pressão do gás ($A_p p_t$) resiste contra a face do pistão. A força resultante acelera a massa ($M_p \dot{v}_p$), vence o atrito ($B_p v_p$) e comprime a mola ($K_p x_p$).

2. **Definição de Velocidade do Pistão (cinemática):**
   $$\frac{dx_p(t)}{dt} = v_p(t)$$
   - *Leitura física:* Apenas conecta a posição $x_p$ à velocidade $v_p$. Substituindo na Eq. 1, obtemos uma equação de 2ª ordem em $x_p$ (ou envolvendo integral de $v_p$).

3. **Acústica do Gás — Inércia Fluida (equivalente à Lei de Newton no fluido):**
   $$\frac{dv_f(t)}{dt} + R_f v_f(t) = A_p p_t(t)$$
   - *Leitura física:* A pressão do gás $p_t(t)$ impulsiona o escoamento $v_f(t)$ contra a inércia da coluna de gás ($L_f \dot{v}_f$) e o atrito viscoso ($R_f v_f$).

4. **Acústica do Gás — Compressibilidade (conservação de massa / efeito "mola do gás"):**
   $$C_f\frac{dp_t(t)}{dt} = A_p v_p(t) - v_f(t)$$
   - *Leitura física:* O pistão desloca uma vazão $A_p v_p(t)$ para dentro da câmara, enquanto $v_f(t)$ escoa para o tubo. A diferença entre o que entra e o que sai comprime o gás, fazendo a pressão $p_t(t)$ subir na taxa $C_f \dot{p}_t$.

5. **Transferência de Calor no Regenerador (balanço de energia térmica):**
   $$C_{th}\frac{dT_f(t)}{dt} + H_r T_f(t) = K_{term} v_f(t)$$
   - *Leitura física:* O fluxo oscilatório de gás $v_f(t)$ entrega/retira potência térmica proporcional a $K_{term} v_f$. Essa energia parte aquece/resfria a ponta fria ($C_{th} \dot{T}_f$) e parte dissipa pelas perdas térmicas ($H_r T_f$).

> ### Objetivo
> Obtenção da Função de Transferência literal no domínio de Laplace (com condições iniciais nulas):
> $$H(s) = \frac{T_f(s)}{V_c(s)}$$ 

---

## 4. Dedução Literal Passo a Passo da EDO

O objetivo é eliminar sistematicamente as quatro variáveis de estado intermediárias ($x_p, v_p, p_t, v_f$) a partir das Equações (1)–(5), obtendo uma única Equação Diferencial Ordinária linear relacionando a entrada $v_c(t)$ à saída $T_f(t)$.

Para manter a álgebra enxuta e sem frações intermediárias, aplica-se a estratégia **"de trás para frente"** (da saída $T_f$ até a entrada $v_c$), explorando o fato de que $T_f(t)$ aparece exclusivamente na Equação (5) (acoplamento em cascata).

A estratégia central adotada pelo colega consiste em **eliminar primeiro a pressão $p_t$ e a velocidade $V_p$** (mantendo a posição $X_p$ como variável mecânica principal), introduzir o **operador diferencial $D = \frac{d}{dt}$**, construir dois polinômios de operadores auxiliares — **$P(D)$** (2ª ordem) e **$Q(D)$** (4ª ordem) — e então acoplar a Equação (5) para eliminar $X_p$ e chegar à EDO final.


### Passo 1 — Eliminação de $p_t$ e $V_p$ entre as Equações 3, 4 e 2


1. Parte da Equação (3):
   $$L_f\frac{dV_f}{dt} + R_f V_f = A_p p_t$$
2. Deriva ambos os lados em relação ao tempo $t$:
   $$L_f\frac{d^2 V_f}{dt^2} + R_f\frac{dV_f}{dt} = A_p\frac{dp_t}{dt}$$
3. Isola $\frac{dp_t}{dt}$ na Equação (4):
   $$\frac{dp_t}{dt} = \frac{A_p V_p - V_f}{C_f}$$
4. Substitui na expressão derivada da Equação (3):
   $$L_f\frac{d^2 V_f}{dt^2} + R_f\frac{dV_f}{dt} = A_p\frac{A_p V_p - V_f}{C_f}$$
5. Multiplica ambos os lados por $C_f$:
   $$C_f L_f\frac{d^2 V_f}{dt^2} + C_f R_f\frac{dV_f}{dt} = A_p^2 V_p - A_p V_f$$
6. Aplica a Equação (2) ($V_p = \frac{dX_p}{dt}$) e reorganiza isolando o termo de $X_p$:
   $$A_p^2\frac{dX_p}{dt} = C_f L_f\frac{d^2 V_f}{dt^2} + C_f R_f\frac{dV_f}{dt} + A_p V_f$$

> *Resultado da Passo 1:* a pressão $p_t$ e a velocidade $V_p$ são eliminadas, estabelecendo uma relação direta entre a vazão volumétrica $V_f$ e o movimento do pistão $X_p$.


---

### Passo 2 — Eliminação de $p_t$ e $V_p$ na Dinâmica do Pistão — Eq. 1 

1. Parte da Equação (1):
   $$M_p\frac{dV_p}{dt} + B_p V_p + K_p X_p = K_e V_c - A_p p_t$$
2. Substitui diretamente a Equação (2) ($V_p = \frac{dX_p}{dt}$ e $\frac{dV_p}{dt} = \frac{d^2 X_p}{dt^2}$) e a Equação (3) ($A_p p_t = L_f\frac{dV_f}{dt} + R_f V_f$):
   $$M_p\frac{d^2 X_p}{dt^2} + B_p\frac{dX_p}{dt} + K_p X_p = K_e V_c - L_f\frac{dV_f}{dt} - R_f V_f$$
3. Isola o termo de entrada $K_e V_c$:
   $$K_e V_c = M_p\frac{d^2 X_p}{dt^2} + B_p\frac{dX_p}{dt} + K_p X_p + L_f\frac{dV_f}{dt} + R_f V_f$$

---

### Passo 3 — Introdução do Operador Diferencial $D$ e Definição de $P(D)$ 

Adotando a notação operacional $D \equiv \frac{d}{dt}$ (logo $D^2 \equiv \frac{d^2}{dt^2}$), reescreve o resultado do Passo 1:

$$A_p^2 D X_p = \left(L_f C_f D^2 + R_f C_f D + A_p\right) V_f$$

Define o operador polinomial de 2ª ordem $P(D)$:

$$P(D) = L_f C_f D^2 + R_f C_f D + A_p \quad\Longrightarrow\quad P(D)\,V_f = A_p^2 D X_p$$

Substituindo os valores numéricos ($L_f = 0{,}5$, $C_f = 8{,}0\times 10^{-4}$, $R_f = 12$, $A_p = 0{,}05$), já calcula imediatamente a forma numérica de $P(D)$:

$$P(D) = 0{,}0004 D^2 + 0{,}0096 D + 0{,}05$$

---

### Passo 4 — Eliminação de $V_f$ e Construção do Operador $Q(D)$ 

1. Escreve a equação do Passo 2 em termos do operador $D$:
   $$\left(M_p D^2 + B_p D + K_p\right) X_p = K_e V_c - \left(L_f D + R_f\right) V_f$$
2. Aplica o operador $P(D)$ em ambos os membros:
   $$P(D)\left(M_p D^2 + B_p D + K_p\right) X_p = K_e P(D) V_c - P(D)\left(L_f D + R_f\right) V_f$$
3. Usando a **comutatividade de operadores diferenciais lineares com coeficientes constantes**, troca a ordem $P(D)(L_f D + R_f) V_f = (L_f D + R_f)\,[P(D) V_f]$ e substitui $P(D) V_f = A_p^2 D X_p$:
   $$P(D)\left(M_p D^2 + B_p D + K_p\right) X_p = K_e P(D) V_c - A_p^2\left(L_f D + R_f\right) D X_p$$
4. Agrupa os termos que multiplicam $X_p$ no mesmo membro:
   $$\left[P(D)\left(M_p D^2 + B_p D + K_p\right) + A_p^2 D\left(L_f D + R_f\right)\right] X_p = K_e P(D) V_c$$
5. Define o operador polinomial de 4ª ordem $Q(D)$:
   $$Q(D) = P(D)\left(M_p D^2 + B_p D + K_p\right) + A_p^2 D\left(L_f D + R_f\right) \quad\Longrightarrow\quad Q(D)\,X_p = K_e P(D) V_c$$
6. **Expansão de $Q(D)$ e cálculo numérico (Slide 11):** substituindo $P(D)$ e agrupando potências iguais de $D$, obtém:
   $$Q(D) = q_4 D^4 + q_3 D^3 + q_2 D^2 + q_1 D + q_0$$
   com:
   - $q_4 = M_p L_f C_f = 0{,}00048$
   - $q_3 = M_p R_f C_f + B_p L_f C_f = 0{,}01472$
   - $q_2 = M_p A_p + B_p R_f C_f + K_p L_f C_f + A_p^2 L_f = 0{,}73805$
   - $q_1 = B_p A_p + K_p R_f C_f + A_p^2 R_f = 14{,}83$
   - $q_0 = K_p A_p = 75$

   Logo:
   $$Q(D) = 0{,}00048 D^4 + 0{,}01472 D^3 + 0{,}73805 D^2 + 14{,}83 D + 75$$

---

### Passo 5 — Acoplamento Térmico, Eliminação de $X_p$ e EDO Final 

1. Escreve a Equação (5) em forma operacional:
   $$\left(C_{th} D + H_r\right) T_f = K_{term} V_f$$
2. Aplica $P(D)$ nos dois lados e substitui $P(D) V_f = A_p^2 D X_p$:
   $$P(D)\left(C_{th} D + H_r\right) T_f = K_{term} A_p^2 D X_p$$
3. Aplica $Q(D)$ nos dois lados e substitui $Q(D) X_p = K_e P(D) V_c$:
   $$Q(D) P(D)\left(C_{th} D + H_r\right) T_f = K_{term} A_p^2 D K_e P(D) V_c$$
4. **Cancelamento do operador comum $P(D)$** em ambos os membros (válido sob condições iniciais nulas) e reorganização:
   $$\left(C_{th} D + H_r\right) Q(D)\,T_f = K_e A_p^2 K_{term} D V_c$$
5. Calcula os fatores externos:
   - $d_1 = K_e A_p^2 K_{term} = 5(0{,}05)^2(250) = 3{,}125$
   - $C_{th} D + H_r = 10 D + 1{,}5$
6. Expande $(10 D + 1{,}5)(0{,}00048 D^4 + 0{,}01472 D^3 + 0{,}73805 D^2 + 14{,}83 D + 75) T_f = 3{,}125 D V_c$, obtendo a **EDO de 5ª ordem no domínio do tempo** (Slide 13):

$$0{,}0048\frac{d^5 T_f}{dt^5} + 0{,}14792\frac{d^4 T_f}{dt^4} + 7{,}40258\frac{d^3 T_f}{dt^3} + 149{,}407075\frac{d^2 T_f}{dt^2} + 772{,}245\frac{dT_f}{dt} + 112{,}5 T_f = 3{,}125\frac{dV_c}{dt}$$

com as relações algébricas e numéricas:
- $c_5 = C_{th} q_4 = 0{,}0048$
- $c_4 = C_{th} q_3 + H_r q_4 = 0{,}14792$
- $c_3 = C_{th} q_2 + H_r q_3 = 7{,}40258$
- $c_2 = C_{th} q_1 + H_r q_2 = 149{,}407075$
- $c_1 = C_{th} q_0 + H_r q_1 = 772{,}245$
- $c_0 = H_r q_0 = 112{,}5$
- $d_1 = K_e A_p^2 K_{term} = 3{,}125$

---

### Passo 6 — Transformada de Laplace e Função de Transferência $H(s)$ 

Aplicando a Transformada de Laplace com condições iniciais nulas ($\mathcal{L}\left\{\frac{d^n f(t)}{dt^n}\right\} = s^n F(s)$) e isolando $T_f(s)/V_c(s)$:

$$\left(0{,}0048 s^5 + 0{,}14792 s^4 + 7{,}40258 s^3 + 149{,}407075 s^2 + 772{,}245 s + 112{,}5\right) T_f(s) = 3{,}125\, s\, V_c(s)$$

$$H(s) = \frac{T_f(s)}{V_c(s)} = \frac{3{,}125\, s}{0{,}0048 s^5 + 0{,}14792 s^4 + 7{,}40258 s^3 + 149{,}407075 s^2 + 772{,}245 s + 112{,}5}$$

Destaca duas conclusões imediatas:
- **Ganho estático nulo ($H(0) = 0$):** devido ao fator $s$ no numerador, uma entrada constante não produz variação permanente em $T_f(t)$;
- **Sistema estritamente próprio:** grau do numerador ($1$) menor que o grau do denominador ($5$).

---

## 5. Cálculo Analítico-Numérico Passo a Passo dos Zeros e Polos 

Antes mesmo de ir para o recurso computacional, nos preocupamos em encontrar cada uma das raízes do polinômio de 5º grau** utilizando métodos clássicos de Álgebra e Cálculo Numérico:

### 3.1 Zero Finito e Primeiro Polo 

1. **Zero:** $3{,}125 s = 0 \implies \mathbf{z_1 = 0}$ (na origem do plano complexo).
2. **Primeiro polo ($p_1$):** aproveita o fator térmico conhecido $(C_{th} s + H_r) = 10 s + 1{,}5 = 0 \implies \mathbf{p_1 = -0{,}15}$.
3. **Redução de grau por Briot-Ruffini (divisão por $s + 0{,}15$):**

| Etapa | $s^5$ | $s^4$ | $s^3$ | $s^2$ | $s^1$ | $s^0$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Coeficientes** | $0{,}0048$ | $0{,}14792$ | $7{,}40258$ | $149{,}407075$ | $772{,}245$ | $112{,}5$ |
| **Produtos ($\times (-0{,}15)$)** | — | $-0{,}00072$ | $-0{,}02208$ | $-1{,}107075$ | $-22{,}245$ | $-112{,}5$ |
| **Resultado** | $0{,}0048$ | $0{,}1472$ | $7{,}3805$ | $148{,}3$ | $750$ | **$0$** |

   O resto nulo confirma que $p_1 = -0{,}15$ é raiz exata e produz o polinômio quociente de 4º grau:
   $$10 Q(s) = 0{,}0048 s^4 + 0{,}1472 s^3 + 7{,}3805 s^2 + 148{,}3 s + 750$$

### 3.2 Polos Restantes via Newton-Raphson, Briot-Ruffini e Bhaskara 

1. **Normalização do polinômio (divisão por $0{,}0048$):**
   $$f(s) = s^4 + 30{,}6667 s^3 + 1537{,}604167 s^2 + 30895{,}8333 s + 156250$$
2. **Método de Newton-Raphson** ($s_{n+1} = s_n - \frac{f(s_n)}{f'(s_n)}$): partindo dos chutes iniciais $s_0 = -16$ e $s_0 = -8$, converge para as duas raízes reais:
   $$p_2 \approx -16{,}39 \quad (-16{,}385267) \qquad\text{e}\qquad p_3 \approx -7{,}61 \quad (-7{,}611562)$$
3. **Duas novas divisões por Briot-Ruffini** pelos fatores $(s + 16{,}39)$ e $(s + 7{,}61)$ reduzem $f(s)$ à equação quadrática:
   $$s^2 + 6{,}67 s + 1252{,}8377 = 0$$
4. **Fórmula de Bhaskara ($\Delta < 0$):** fornece o par de polos complexos conjugados:
   $$p_{4,5} \approx -3{,}33 \pm j35{,}24 \quad (-3{,}334919 \pm j35{,}237906)$$

### 3.3 Associação Física dos Polos aos Subsistemas 

| Polo | Subsistema Físico Associado | Variáveis Relacionadas |
| :--- | :--- | :--- |
| $p_1 = -0{,}15$ | Regenerador térmico poroso | $T_f$ |
| $p_2 = -16{,}385267$ | Compressor linear eletrodinâmico e coluna de gás hélio | $X_p, V_p, V_f, P_t$ |
| $p_3 = -7{,}611562$ | Compressor linear eletrodinâmico e coluna de gás hélio | $X_p, V_p, V_f, P_t$ |
| $p_4 = -3{,}334919 + j35{,}237906$ | Compressor linear eletrodinâmico e coluna de gás hélio | $X_p, V_p, V_f, P_t$ |
| $p_5 = -3{,}334919 - j35{,}237906$ | Compressor linear eletrodinâmico e coluna de gás hélio | $X_p, V_p, V_f, P_t$ |

---


## 6. Objetivo e Diretriz Computacional

Foi desenvolvido o programa genérico [Projeto5.py](Projeto5.py) em Python (utilizando `numpy` e `matplotlib`), capaz de receber como entrada os coeficientes polinomiais de **qualquer** Função de Transferência racional de $n$-ésima ordem no domínio de Laplace (condições iniciais nulas):

$$H(s) = \frac{Y(s)}{X(s)} = \frac{\sum_{j=0}^{m} b_j s^j}{\sum_{i=0}^{n} a_i s^i}$$

A partir dos vetores de entrada `b` (numerador) e `a` (denominador) em ordem decrescente de potências de $s$, o programa gera automaticamente todas as saídas exigidas:

1. **Análise de causalidade e estabilidade (BIBO) no domínio $s$;**
2. **Diagrama no plano complexo $s$** (com polos, zeros, eixo imaginário $j\omega$, fronteira e região da RDC);
3. **Listagem completa de polos, zeros e Região de Convergência (RDC / ROC).**

---

## 6.1 Estrutura e Funcionamento do Script (`Projeto5.py`)

O código foi modularizado em quatro blocos principais:

| Componente em `Projeto5.py` | Responsabilidade |
| :--- | :--- |
| `limpar_coeficientes(coeffs)` | Remove zeros à esquerda para identificar corretamente os graus reais $m$ e $n$ de $B(s)$ e $A(s)$. |
| `analisar_sistema(b, a, nome)` | Calcula raízes (`np.roots`), identifica o polo mais à direita ($\sigma_{\max}$), determina a RDC causal ($\operatorname{Re}(s) > \sigma_{\max}$) e avalia a estabilidade BIBO pela inclusão do eixo imaginário $j\omega$ na RDC. |
| `imprimir_relatorio(res)` | Formata e imprime no terminal o diagnóstico completo de zeros, polos, RDC, causalidade e estabilidade. |
| `plotar_plano_s(...)` / `plotar_comparativo(...)` | Gera o diagrama no plano $s$ com painel completo + ampliação automática na região da origem (quando o polo mais à direita é muito próximo de $0$) e o comparativo entre cenários. |

### Critérios Matemáticos Implementados no Domínio $s$

- **Zeros e Polos:** raízes de $B(s) = 0$ (zeros finitos, marcados com `○`) e de $A(s) = 0$ (polos, marcados com `×`), ordenados da maior para a menor parte real (destacando o **polo mais à direita** em $p_1$).
- **Causalidade e Região de Convergência (RDC / ROC):** sob a hipótese de realização física causal (Transformada de Laplace unilateral), a **RDC de um sistema causal** é sempre o **semiplano aberto à direita do polo mais à direita**:
  $$\text{RDC} = \left\{ s \in \mathbb{C} \;\middle|\; \operatorname{Re}(s) > \sigma_{\max} \right\}, \qquad \sigma_{\max} = \max_i \operatorname{Re}(p_i)$$
- **Estabilidade BIBO:** um sistema LTI é estável BIBO se, e somente se, sua **RDC contiver o eixo imaginário $j\omega$** ($\operatorname{Re}(s) = 0$). Para um sistema causal ($\operatorname{Re}(s) > \sigma_{\max}$), isso equivale a verificar:
  - Todos os polos com $\operatorname{Re}(p_i) < 0$ ($\sigma_{\max} < 0$, todos no Semiplano Esquerdo — **SPE**) $\implies$ a RDC contém o eixo $j\omega$ $\implies$ **ESTÁVEL (BIBO)**;
  - Algum polo com $\operatorname{Re}(p_i) > 0$ (no Semiplano Direito — **SPD**) $\implies$ a RDC não contém o eixo $j\omega$ $\implies$ **INSTÁVEL**;
  - Polo(s) simples sobre o eixo $j\omega$ ($\sigma_{\max} = 0$, sem polos no SPD) $\implies$ a RDC aberta $\operatorname{Re}(s) > 0$ não contém o eixo $j\omega$ $\implies$ **Marginalmente estável** (não BIBO-estável); polos repetidos sobre $j\omega$ $\implies$ **INSTÁVEL**.

---

## 7 Resultados Obtidos 

Conforme deduzido na Parte escrita — e validado também de forma analítico-numérica por Briot-Ruffini, Newton-Raphson e Bhaskara —, a Função de Transferência oficial do sistema de refrigeração criogênica por pulso de tubo é:

$$H(s) = \frac{3{,}125\, s}{0{,}0048\, s^5 + 0{,}14792\, s^4 + 7{,}40258\, s^3 + 149{,}407075\, s^2 + 772{,}245\, s + 112{,}5}$$

- **Entrada do programa:**
  - `b = [3.125, 0.0]` (grau $m = 1$)
  - `a = [0.0048, 0.14792, 7.40258, 149.407075, 772.245, 112.5]` (grau $n = 5$)

### 7.1 Zeros, Polos e Associação Física

| Singularidade | Coordenada no Plano $s$ ($\text{rad/s}$) | Região | Subsistema Associado e Interpretação Física |
| :---: | :---: | :---: | :--- |
| **$z_1$ (Zero)** | $0{,}0000$ | Origem | Ganho estático nulo ($H(0) = 0$): uma entrada constante (DC) não gera oscilação sustentada de gás nem refrigeração — o compressor exige tensão alternada (AC). |
| **$p_1$ (Polo)** | $-0{,}1500$ | SPE | **Regenerador térmico poroso ($T_f$):** polo real dominante ($-H_r/C_{th} = -1{,}5/10$), com constante de tempo lenta $\tau \approx 6{,}67\ \text{s}$. Por ser o **polo mais à direita**, define a fronteira da RDC. |
| **$p_2, p_3$ (Polos)** | $-3{,}3349 \pm 35{,}2379j$ | SPE | **Compressor + Coluna de Hélio ($X_p, V_p, V_f, P_t$):** par complexo conjugado subamortecido com decaimento exponencial estável. |
| **$p_4$ (Polo)** | $-7{,}6116$ | SPE | **Compressor + Coluna de Hélio ($X_p, V_p, V_f, P_t$):** modo real amortecido do sistema eletromecânico-acústico acoplado. |
| **$p_5$ (Polo)** | $-16{,}3853$ | SPE | **Compressor + Coluna de Hélio ($X_p, V_p, V_f, P_t$):** modo real mais rápido do sistema acoplado ($\tau \approx 0{,}061\ \text{s}$). |

### 7.2 Diagnóstico de Causalidade, Estabilidade e RDC

- **Causalidade e RDC:** pela hipótese de realização física causal, a Região de Convergência fica no semiplano aberto à direita do **polo mais à direita** ($\sigma_{\max} = -0{,}1500$):
  $$\text{RDC}: \quad \operatorname{Re}(s) > -0{,}1500$$
- **Estabilidade BIBO:** todos os 5 polos possuem $\operatorname{Re}(p_i) < 0$ (Semiplano Esquerdo) e a RDC causal **contém o eixo imaginário $j\omega$** ($\operatorname{Re}(s) = 0$). Conclui-se que o sistema é **CAUSAL e ESTÁVEL (BIBO)**.


### 7.3 Diagrama no Plano $s$

O gráfico abaixo apresenta, à esquerda, o plano $s$ completo com todos os 5 polos e o zero na origem e, à direita, a ampliação na vizinhança da origem evidenciando o polo mais à direita $p_1 = -0{,}15$, o zero $z_1 = 0$ e a inclusão do eixo imaginário $j\omega$ dentro da RDC:

![Diagrama no Plano s — Projeto 5 (Modelo Oficial com Ap)](/images/plano_s_proj5.png)

---

### 8. Inconsistências - Nota Técnica sobre Alinhamento do Modelo e Divergências Analíticas no Enunciado

Em consonância com a observação presente no enunciado (*"Obs: possíveis inconsistências na EDO e constantes podem ocorrer"*) e conforme alinhamento com o professor, registram-se os seguintes pontos técnicos:

1. **Adoção oficial da Equação (3) com $A_p p_t(t)$ e demonstração da divergência analítica:**
   - **Modelo adotado na modelagem final (validado pelo professor):** mantém-se a Equação (3), isto é, $L_f\frac{dv_f}{dt} + R_f v_f = A_p p_t$. Deduções rigorosas a partir dessa equação produzem fatores explícitos de $A_p$ em $c_3, c_2, c_1, c_0$ e $A_p^2$ em $d_1$, divergindo das constantes analíticas impressas no enunciado.
   - **Origem da divergência (modelo alternativo sem $A_p$):** verifica-se analiticamente que as constantes $c_5, c_4, c_2, c_1, c_0$ e $d_1$ listadas no documento do projeto correspondem à formulação sem o fator $A_p$ na Equação (3) ($L_f\dot{v}_f + R_f v_f = p_t$). Esse modelo sem $A_p$ é citado apenas para **demonstrar a divergência analítica** entre as Equações Fundamentais e a seção de constantes do enunciado.
   - **Invariância da estabilidade e da RDC:** ressalta-se que **ambos os modelos** (com $A_p$ e sem $A_p$, quando deduzidos corretamente) são **causais e estáveis (BIBO)**, apresentando exatamente a mesma Região de Convergência $\operatorname{Re}(s) > -0{,}15$ (governada pelo polo térmico dominante $p_1 = -H_r/C_{th} = -0{,}15$). A escolha altera os coeficientes numéricos e a distribuição dos polos internos do gás, mas **não altera a estabilidade do sistema**.

2. **Inconsistência algébrica em $c_3$ no enunciado:**
   Na seção de constantes do documento projeto, a expressão impressa para $c_3$ contém ainda um erro de transcrição algébrica (termos extras em $H_r$ e omissão de termos em $C_{th}$), o que derrubaria $c_3$ para $0{,}924455$ e deslocaria artificialmente dois polos para o semiplano direito (falsa instabilidade). A dedução passo a passo na Seção 3 elimina esse erro.

3. **Unidade de $K_{term}$ na Equação (5):**
   O lado esquerdo da Equação (5) possui dimensão de potência térmica em Watts ($\text{W}$). Para homogeneidade dimensional com $v_f$ em $\text{m}^3/\text{s}$, a unidade coerente de $K_{term}$ é $\text{W/(m}^3\text{/s)}$ (ou $\text{J/m}^3$), em vez de $\text{K/(m}^3\text{/s)}$ como listado no enunciado. Essa observação não altera os cálculos algébricos nem os valores numéricos.


## 8.1 Comparativo Analítico no Plano $s$

Para ilustrar computacionalmente a divergência analítica entre o **Modelo A (com $A_p$, validado pelo professor)**, o **Modelo B (sem $A_p$, comparativo)** e as constantes do enunciado sem correção em $c_3$, a opção `--comparar` executa o mesmo motor de análise para os três cenários:

| Cenário | Coeficientes do Denominador (`a`) | Polos Encontrados | RDC Causal | Estabilidade BIBO |
| :--- | :--- | :--- | :---: | :---: |
| **1. Oficial Adotado (Modelo A — com $A_p$)** | `[0.0048, 0.14792, 7.40258, 149.407075, 772.245, 112.5]` | $-0{,}15$;\; $-7{,}61$;\; $-16{,}39$;\; $-3{,}33 \pm 35{,}24j$ | $\operatorname{Re}(s) > -0{,}15$ | **Estável** |
| **2. Comparativo Analítico (Modelo B — sem $A_p$)** | `[0.0048, 0.14792, 18.80258, 227.117075, 15033.645, 2250.0]` | $-0{,}15$;\; $-3{,}36 \pm 35{,}17j$;\; $-11{,}97 \pm 48{,}58j$ | $\operatorname{Re}(s) > -0{,}15$ | **Estável** |
| **3. Enunciado s/ Correção ($c_3 = 0{,}924455$)** | `[0.0048, 0.14792, 0.924455, 227.117075, 15033.645, 2250.0]` | **$+22{,}27 \pm 34{,}85j$**;\; $-0{,}15$;\; $-37{,}60 \pm 20{,}32j$ | $\operatorname{Re}(s) > +22{,}27$ | **Instável** |

![Comparativo no Plano s — Modelo Oficial vs. Divergências Analíticas](/images\plano_s_comparativo.png)

**Observação-chave:** confirma-se numericamente e graficamente que tanto o **Modelo A (com $A_p$)** quanto o **Modelo B (sem $A_p$)** são **causais e estáveis com a mesma RDC $\operatorname{Re}(s) > -0{,}15$** — a escolha altera os coeficientes, mas não altera a estabilidade do sistema. A instabilidade no Cenário 3 decorre exclusivamente do erro algébrico em $c_3$ no enunciado original.
