
# Projeto 5: Sistema de Refrigeração Criogênica por Pulso de Tubo para Sensores de Satélites Quantum

**Contexto:** Sensores quânticos operam perto do zero absoluto. Para resfriá-los sem vibrações espúrias, usa-se um refrigerador de pulso de tubo alimentado por um compressor acústico linear.

## Componentes Físicos e Variáveis

- **Compressor Linear Eletrodinâmico (2º Ordem):** Um pistão acionado por bobina móvel apresenta comportamento mecânico de massa-mola-amortecedor acoplado eletricamente.

- **Coluna de Gás Hélio no Tubo (2º Ordem):** O Hélio oscila acusticamente dentro do tubo, modelado como uma coluna compressível com inércia de fluxo e compressibilidade hidráulica.

- **Regenerador Térmico Poroso (1º Ordem):** A malha porosa retém calor, descrita por dinâmica térmica de 1º ordem para o perfil de temperatura da parede fria.

- **Variáveis de Estado:** $x_p(t)$ (posição do pistão), $v_p(t)$ (velocidade do pistão), $p_t(t)$ (pressão acústica), $v_f(t)$ (velocidade do volume de gás), $T_f(t)$ (temperatura na extremidade fria).

- **Parâmetros Adotados:**

  $$C_{th}=10\ \text{J/K},\quad H_r=1{,}5\ \text{W/K},\quad L_f=0{,}5\ \text{kg/m}^4,\quad R_f=12\ \text{Ns/m}^5$$

  $$C_f=8{,}0\times10^{-4}\ \text{m}^5/\text{N},\quad M_p=1{,}2\ \text{kg},\quad B_p=8\ \text{Ns/m}$$

  $$K_p=1500\ \text{N/m},\quad A_p=0{,}05\ \text{m}^2,\quad K_{term}=250\ \text{K/(m}^3\text{/s)},\quad K_e=5\ \text{N/V}$$

## O Desafio da Modelagem

Deduzir a EDO e a função de transferência $H(s)=\frac{T_f(s)}{V_c(s)}$ que dita a temperatura na extremidade fria do sensor ($T_f(t)$) a partir da tensão alternada aplicada no compressor elétrico ($v_c(t)$).

## Estrutura Literal da EDO

A relação entre a entrada de tensão $v_c(t)$ e a temperatura de saída $T_f(t)$ é dada por:

$$
c_5\frac{d^5T_f(t)}{dt^5}
+c_4\frac{d^4T_f(t)}{dt^4}
+c_3\frac{d^3T_f(t)}{dt^3}
+c_2\frac{d^2T_f(t)}{dt^2}
+c_1\frac{dT_f(t)}{dt}
+c_0T_f(t)
=d_1\frac{dv_c(t)}{dt}
$$

## Dedução Analítica das Constantes

- $c_5=M_p\cdot L_f\cdot C_f\cdot C_{th}$

- $c_4=M_p\cdot L_f\cdot C_f\cdot H_r+
(M_p\cdot R_f\cdot C_f+B_p\cdot L_f\cdot C_f)\cdot C_{th}$

- $\begin{aligned} c_3={}&(M_p\cdot R_f\cdot C_f+B_p\cdot L_f\cdot C_f\\
&+B_p\cdot R_f\cdot C_f+A_p^2\cdot L_f)\cdot H_r\\
&+(M_p\cdot L_f\cdot C_f+B_p\cdot R_f\cdot C_f\\
&+A_p^2\cdot L_f)\cdot C_{th} \end{aligned}$

- $\begin{aligned}
c_2={}&(M_p+K_p\cdot L_f\cdot C_f+B_p\cdot R_f\cdot C_f\\
&+A_p^2\cdot L_f)\cdot H_r\\
&+(B_p+K_p\cdot R_f\cdot C_f+A_p^2\cdot R_f)\cdot C_{th}
\end{aligned}$

- $c_1=(B_p+K_p\cdot R_f\cdot C_f+A_p^2\cdot R_f)\cdot H_r+K_p\cdot C_{th}$

- $c_0=K_p\cdot H_r$

- $d_1=K_e\cdot A_p\cdot K_{term}$

## Equações Fundamentais

- **Dinâmica Eletromecânica do Pistão:**

  $$M_p\frac{dv_p(t)}{dt}+B_pv_p(t)+K_px_p(t)=K_ev_c(t)-A_pp_t(t)$$

- **Definição de Velocidade do Pistão:**

  $$\frac{dx_p(t)}{dt}=v_p(t)$$

- **Acústica do Gás (Inércia Fluida):**

  $$L_f\frac{dv_f(t)}{dt}+R_fv_f(t)=A_pp_t(t)$$

- **Acústica do Gás (Compressibilidade):**

  $$C_f\frac{dp_t(t)}{dt}=A_pv_p(t)-v_f(t)$$

- **Transferência de Calor no Regenerador:**

  $$C_{th}\frac{dT_f(t)}{dt}+H_rT_f(t)=K_{term}v_f(t)$$

  *(o fluxo acústico $v_f$ transporta a entalpia que resfria a ponta)*

---

## O que deve ser pontuado e solicitado

### Parte I - Desenvolvimento de escrita.
1. A equação diferencial ordinária EDO que rege o modelo matemático do sistema sorteado. A EDO deve ser modelada de forma literal, ou seja, passo a passo.
2. A funçãao de transferência H(s) de forma literal no domínio de Laplace.
   
### Parte II - Recurso computacional - O programa deve ter como entrada os coeficientes de H(s). E as saídas serão:
1. Análise de causalidade e estabilidade no domínio s.
2. Traçar o diagrama no plano s.
3. Polos, zeros e Região de Convergência (RDC/ROC).
Obs: possíveis inconsistências na EDO e constantes podem ocorrer.

## Diretriz para Transformação para o Domínio de Laplace

Para a modelagem computacional da Função de Transferência $H(s)$ de forma unificada e homogênea de $n$-ésima ordem, os discentes deverão aplicar a Transformada de Laplace unilateral considerando condições iniciais nulas:

$$
\mathcal{L}\left\{\frac{d^m y(t)}{dt^m}\right\}=s^mY(s)
\quad\Longrightarrow\quad
H(s)=\frac{Y(s)}{X(s)}=\frac{\sum_{j=0}^{m}b_js^j}{\sum_{i=0}^{n}a_is^i}
$$