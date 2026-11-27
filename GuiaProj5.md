# Guia de Compreensão e Orientação — Projeto 5

> **Referência:** [Proj5.md](Proj5.md)  
> **Tema:** Sistema de Refrigeração Criogênica por Pulso de Tubo para Sensores de Satélites Quantum  
> **Objetivo deste documento:** Contextualizar o problema físico, traduzir as equações do modelo, esclarecer exatamente o que deve ser entregue (especialmente na **Parte I — Escrita**) e alertar sobre inconsistências existentes no enunciado antes de iniciar o desenvolvimento.

---

## 1. O Contexto Físico: o que é esse sistema, na prática?

Em satélites com **sensores quânticos** (como magnetômetros supercondutores ou detectores infravermelhos de altíssima precisão), o sensor precisa operar em temperaturas **criogênicas** (muito próximas do zero absoluto) para reduzir o ruído térmico.

O grande desafio em um satélite é que **refrigeradores mecânicos comuns vibram demais** — e qualquer vibração estraga a medição do sensor quântico.

A solução adotada pela engenharia aeroespacial é o **Refrigerador por Pulso de Tubo (*Pulse Tube Cryocooler*)**:
- Na ponta onde fica o sensor (a **extremidade fria**), **não existe nenhuma peça mecânica móvel**.
- O "motor" do sistema — um **compressor acústico linear** — fica isolado na outra ponta. Ele empurra e puxa gás Hélio em alta frequência (como um alto-falante pressurizado), gerando ondas de pressão acústica dentro de um tubo.
- Essas ondas fazem o gás Hélio oscilar através de uma malha porosa chamada **regenerador térmico**, que troca calor de forma periódica e retira energia térmica da ponta fria, abaixando a temperatura $T_f(t)$.

### Visão Geral em Cadeia (Causa e Efeito)

Você pode enxergar o Projeto 5 como **3 blocos físicos ligados em série** (com uma interação de vai-e-volta entre os dois primeiros):

```mermaid
flowchart LR
    U["Entrada: Tensão elétrica v_c(t)"] --> B1["1. Compressor Linear (2ª ordem) - Eletromecânico"]
    B1 -- "Pistão empurra o gás (A_p · v_p)" --> B2["2. Coluna de Hélio (2ª ordem) - Acústico/Fluido"]
    B2 -- "Pressão empurra pistão de volta (-A_p · p_t)" --> B1
    B2 -- "Fluxo acústico v_f(t)" --> B3["3. Regenerador (1ª ordem) - Térmico"]
    B3 --> Y["Saída: Temperatura fria T_f(t)"]
```

> **Por que a EDO final é de 5ª ordem?**  
> Porque o sistema tem **5 elementos armazenadores de energia** (5 variáveis de estado):
> - **2ª ordem** no compressor mecânico (inércia da massa $M_p$ + elasticidade da mola $K_p$);
> - **2ª ordem** no gás Hélio (inércia acústica do fluxo $L_f$ + compressibilidade do gás $C_f$);
> - **1ª ordem** no regenerador térmico (capacitância térmica $C_{th}$).
> 
> Somando as ordens: $2 + 2 + 1 = \mathbf{5}$.

### Conexão com o que você já fez antes (Analogia com Circuito RLC)

Se você já trabalhou com o **circuito elétrico RLC série**, os blocos deste projeto seguem exatamente a **mesma lógica matemática**, apenas em domínios físicos diferentes:

| Domínio | Armazenamento cinético/inercial (como $L$) | Dissipação de energia (como $R$) | Armazenamento potencial/capacitivo (como $C$) | Ordem |
| :--- | :--- | :--- | :--- | :---: |
| **Elétrico (RLC)** | Indutor $L$ | Resistor $R$ | Capacitor $C$ | 2ª |
| **Mecânico (Pistão)** | Massa $M_p$ | Amortecedor $B_p$ | Mola $K_p$ (inverso de $C$) | 2ª |
| **Acústico (Hélio)** | Inércia fluida $L_f$ | Resistência viscosa $R_f$ | Compressibilidade $C_f$ | 2ª |
| **Térmico (Regenerador)** | *(não há inércia térmica)* | Condutância térmica $H_r$ | Capacitância térmica $C_{th}$ | 1ª |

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
   $$\text{No enunciado:}\quad L_f\frac{dv_f(t)}{dt} + R_f v_f(t) = A_p p_t(t) \qquad \text{(ver alerta na Seção 5!)}$$
   $$\text{Forma dimensionalmente consistente:}\quad L_f\frac{dv_f(t)}{dt} + R_f v_f(t) = p_t(t)$$
   - *Leitura física:* A pressão do gás $p_t(t)$ impulsiona o escoamento $v_f(t)$ contra a inércia da coluna de gás ($L_f \dot{v}_f$) e o atrito viscoso ($R_f v_f$).

4. **Acústica do Gás — Compressibilidade (conservação de massa / efeito "mola do gás"):**
   $$C_f\frac{dp_t(t)}{dt} = A_p v_p(t) - v_f(t)$$
   - *Leitura física:* O pistão desloca uma vazão $A_p v_p(t)$ para dentro da câmara, enquanto $v_f(t)$ escoa para o tubo. A diferença entre o que entra e o que sai comprime o gás, fazendo a pressão $p_t(t)$ subir na taxa $C_f \dot{p}_t$.

5. **Transferência de Calor no Regenerador (balanço de energia térmica):**
   $$C_{th}\frac{dT_f(t)}{dt} + H_r T_f(t) = K_{term} v_f(t)$$
   - *Leitura física:* O fluxo oscilatório de gás $v_f(t)$ entrega/retira potência térmica proporcional a $K_{term} v_f$. Essa energia parte aquece/resfria a ponta fria ($C_{th} \dot{T}_f$) e parte dissipa pelas perdas térmicas ($H_r T_f$).

### O "Segredo" que facilita toda a modelagem: Acoplamento em Cascata

Repare em um detalhe muito importante: **a variável $T_f(t)$ só aparece na Equação 5!** Ela não volta para influenciar o pistão nem o gás.

Isso significa que o sistema de 5ª ordem se quebra naturalmente em duas partes multiplicativas:

$$H(s) = \frac{T_f(s)}{V_c(s)} = \underbrace{\frac{V_f(s)}{V_c(s)}}_{\text{Bloco Eletromecânico + Acústico (4ª ordem)}} \times \underbrace{\frac{T_f(s)}{V_f(s)}}_{\text{Bloco Térmico (1ª ordem)}}$$

Essa separação evita erros algébricos gigantescos na hora de deduzir a EDO e $H(s)$.

---

## 4. O que exatamente é esperado na atividade?

O enunciado divide a entrega em **duas partes** bem definidas. Veja o que se espera em cada uma:

### Parte I — Desenvolvimento Escrito (seu foco principal agora)

O enunciado pede dois entregáveis literais (ou seja, **mantendo as letras dos parâmetros** $M_p, B_p, K_p, \dots$ sem substituir pelos números antes da hora):

1. **Dedução passo a passo da EDO literal do sistema** relacionando a entrada $v_c(t)$ à saída $T_f(t)$.
2. **Obtenção da Função de Transferência literal $H(s) = \frac{T_f(s)}{V_c(s)}$** no domínio de Laplace (com condições iniciais nulas).

> **Dúvida comum:** *"Mas a estrutura da EDO e as constantes $c_5 \dots c_0, d_1$ já não estão escritas no `Proj5.md`?"*  
> **Resposta:** Estão lá como **referência/molde** do formato final esperado — **inclusive com possíveis erros propositais ou de digitação**, conforme o próprio enunciado avisa na linha 102 (`Obs: possíveis inconsistências na EDO e constantes podem ocorrer`).  
> O que o professor quer avaliar na Parte I é o **processo de dedução**: partir das 5 equações fundamentais e eliminar, passo a passo, todas as variáveis intermediárias ($x_p, v_p, p_t, v_f$) até restar uma única equação contendo apenas $T_f(t)$, $v_c(t)$ e suas derivadas.

#### Roteiro passo a passo para construir a Parte I (sem se perder)

A forma mais limpa de eliminar as variáveis intermediárias é trabalhar **"de trás para frente"** (da saída $T_f$ até a entrada $v_c$):

- **Passo 1 — Isolar $v_f(t)$ a partir da Equação 5 (Bloco Térmico):**
  Escreva $v_f(t)$ em função de $T_f(t)$ e $\frac{dT_f}{dt}$:
  $$v_f(t) = \frac{1}{K_{term}}\left(C_{th}\frac{dT_f}{dt} + H_r T_f\right)$$
  *(Dica: guarde essa substituição para o **final**! Primeiro encontre a EDO de 4ª ordem entre $v_f(t)$ e $v_c(t)$, e só no último passo substitua $v_f$ em função de $T_f$. Isso reduz o tamanho das contas pela metade!)*

- **Passo 2 — Isolar $p_t(t)$ em função de $v_f(t)$ a partir da Equação 3 (Inércia Fluida):**
  *(Verifique antes a inconsistência da Eq. 3 na Seção 5!)*  
  Na forma fisicamente consistente ($p_t$ no lado direito):
  $$p_t(t) = L_f\frac{dv_f}{dt} + R_f v_f$$

- **Passo 3 — Isolar $v_p(t)$ em função de $v_f(t)$ usando a Equação 4 (Compressibilidade):**
  Substitua a expressão de $p_t(t)$ (e sua derivada $\frac{dp_t}{dt}$) na Equação 4 ($C_f \dot{p}_t = A_p v_p - v_f$) para obter $A_p v_p(t)$ puramente em termos de $v_f(t)$, $\dot{v}_f(t)$ e $\ddot{v}_f(t)$:
  $$A_p v_p(t) = v_f + C_f\frac{dp_t}{dt} = L_f C_f \frac{d^2 v_f}{dt^2} + R_f C_f \frac{dv_f}{dt} + v_f$$

- **Passo 4 — Eliminar $x_p(t)$ da Equação 1 (Dinâmica do Pistão):**
  Na Equação 1 aparecem tanto $v_p$ quanto $x_p$. Como $\frac{dx_p}{dt} = v_p$ (Eq. 2), **derive toda a Equação 1 em relação ao tempo** uma vez!
  $$M_p\frac{d^2 v_p}{dt^2} + B_p\frac{dv_p}{dt} + K_p v_p = K_e\frac{dv_c}{dt} - A_p\frac{dp_t}{dt}$$
  *Olha de onde surge o termo $\frac{dv_c(t)}{dt}$ no lado direito da EDO final!* Ele aparece justamente por derivarmos a Equação 1 para eliminar $x_p(t)$!

- **Passo 5 — Juntar tudo na Equação 1 derivada (chegando à EDO de 4ª ordem em $v_f$):**
  Multiplique a Eq. 1 derivada por $A_p$ (para aparecer $A_p v_p$ prontinho), passe o termo $-A_p^2 \frac{dp_t}{dt}$ para o lado esquerdo e substitua $A_p v_p$ (Passo 3) e $p_t$ (Passo 2).  
  Você obterá uma EDO de 4ª ordem relacionando $v_f(t)$ com $\frac{dv_c(t)}{dt}$:
  $$q_4\frac{d^4 v_f}{dt^4} + q_3\frac{d^3 v_f}{dt^3} + q_2\frac{d^2 v_f}{dt^2} + q_1\frac{dv_f}{dt} + q_0 v_f = K_e A_p \frac{dv_c}{dt}$$

- **Passo 6 — Aplicar o Passo 1 ($v_f \to T_f$) para chegar à EDO de 5ª ordem:**
  Substitua $v_f = \frac{1}{K_{term}}\left(C_{th}\frac{dT_f}{dt} + H_r T_f\right)$ na equação do Passo 5 e multiplique tudo por $K_{term}$.  
  Agrupando os termos por ordem da derivada de $T_f(t)$ (de $\frac{d^5 T_f}{dt^5}$ até $T_f$), você obterá explicitamente os coeficientes literais $c_5, c_4, c_3, c_2, c_1, c_0$ e $d_1$:
  $$c_5\frac{d^5T_f}{dt^5} + c_4\frac{d^4T_f}{dt^4} + c_3\frac{d^3T_f}{dt^3} + c_2\frac{d^2T_f}{dt^2} + c_1\frac{dT_f}{dt} + c_0 T_f = d_1\frac{dv_c}{dt}$$
  *Dica de ouro:* Como cada derivada $k$ de $v_f$ gera um termo com $C_{th}$ (derivada $k+1$ de $T_f$) e um termo com $H_r$ (derivada $k$ de $T_f$), os coeficientes finais seguem sempre a regra elegante:
  - $c_5 = q_4 C_{th}$
  - $c_4 = q_4 H_r + q_3 C_{th}$
  - $c_3 = q_3 H_r + q_2 C_{th}$
  - $c_2 = q_2 H_r + q_1 C_{th}$
  - $c_1 = q_1 H_r + q_0 C_{th}$
  - $c_0 = q_0 H_r$
  - $d_1 = K_e A_p K_{term}$

- **Passo 7 — Transformar para o Domínio de Laplace e montar $H(s)$:**
  Seguindo a diretriz do enunciado (Transformada de Laplace unilateral com condições iniciais nulas, onde $\mathcal{L}\left\{\frac{d^m y(t)}{dt^m}\right\} = s^m Y(s)$):
  1. Aplique $\mathcal{L}\{\cdot\}$ em ambos os lados da EDO de 5ª ordem:
     $$(c_5 s^5 + c_4 s^4 + c_3 s^3 + c_2 s^2 + c_1 s + c_0)\,T_f(s) = d_1 s\,V_c(s)$$
  2. Isole a razão saída/entrada $H(s) = \frac{T_f(s)}{V_c(s)}$:
     $$H(s) = \frac{T_f(s)}{V_c(s)} = \frac{d_1 s}{c_5 s^5 + c_4 s^4 + c_3 s^3 + c_2 s^2 + c_1 s + c_0}$$
  3. *(Opcional, mas muito bem-vindo na parte escrita)* Apresente também a versão **substituindo os parâmetros numéricos**, já deixando explícitos os vetores de coeficientes do numerador $b = [b_1, b_0] = [d_1, 0]$ e do denominador $a = [a_5, a_4, a_3, a_2, a_1, a_0] = [c_5, c_4, c_3, c_2, c_1, c_0]$ que alimentarão o programa da Parte II.

#### Estrutura sugerida para o documento escrito (Parte I)

1. **Introdução e Descrição do Sistema:** breve contextualização dos 3 subsistemas físicos e definição das variáveis de entrada, saída e estado.
2. **Equações Fundamentais do Modelo:** listagem das 5 equações originais com explicação física (e justificativa técnica sobre eventuais inconsistências encontradas — ver Seção 5).
3. **Dedução Passo a Passo da EDO Literal:** desenvolvimento algébrico completo (Passos 1 a 6 acima) até a EDO de 5ª ordem e a tabela final dos coeficientes literais $c_5 \dots c_0, d_1$.
4. **Função de Transferência $H(s)$ no Domínio de Laplace:** aplicação da Transformada de Laplace com condições iniciais nulas e expressão literal de $H(s)$.
5. **Cálculo Numérico dos Coeficientes:** substituição dos 11 parâmetros fornecidos para gerar os coeficientes prontos para a Parte II.

---

### Parte II — Recurso Computacional (o que o código precisará fazer)

Quando você partir para a implementação (ex.: em Python com `numpy` / `scipy` / `matplotlib`), o enunciado especifica que:

- **Entrada do programa:** os coeficientes de uma Função de Transferência genérica
  $$H(s) = \frac{\sum_{j=0}^{m} b_j s^j}{\sum_{i=0}^{n} a_i s^i}$$
  Ou seja, o ideal é fazer um programa **genérico** que receba os coeficientes do numerador ($b$) e do denominador ($a$) — e rodá-lo com os coeficientes do Projeto 5.
- **Saídas obrigatórias do programa:**
  1. **Polos, Zeros e Região de Convergência (RDC/ROC):**
     - **Zeros:** raízes do polinômio numerador ($d_1 s = 0 \implies z_1 = 0$). *Interpretação física:* como há um zero na origem ($s = 0$), uma tensão contínua (DC, frequência zero) produz saída estacionária nula — o compressor só bombeia calor se receber tensão **alternada**!
     - **Polos:** as 5 raízes do polinômio denominador ($c_5 s^5 + \dots + c_0 = 0$). Eles revelam as frequências naturais de oscilação (partes imaginárias) e a rapidez com que os transitórios decaem ou crescem (partes reais).
     - **RDC (Região de Convergência):** para um sistema físico **causal**, a RDC é o semiplano aberto à direita do polo de maior parte real:
       $$\text{RDC} = \left\{ s \in \mathbb{C} \;\middle|\; \operatorname{Re}(s) > \max_i \operatorname{Re}(p_i) \right\}$$
  2. **Análise de Causalidade e Estabilidade no domínio $s$:**
     - **Causalidade:** para sistemas LTI representados por função racional $H(s)$, a condição estrutural de realizabilidade causal exige que o grau do numerador não supere o grau do denominador ($m \le n$, sistema *próprio*; aqui $m = 1 < n = 5$, logo é *estritamente próprio*), combinado com a escolha da RDC à direita de todos os polos.
     - **Estabilidade BIBO (entrada limitada $\implies$ saída limitada):** um sistema LTI é estável se, e somente se, sua **RDC incluir o eixo imaginário** ($\operatorname{Re}(s) = 0$). Para um sistema **causal**, isso equivale diretamente a verificar se **todos os polos estão estritamente no Semiplano Esquerdo (SPE)**, isto é, $\operatorname{Re}(p_i) < 0$ para todo $i$.
  3. **Diagrama no Plano $s$ (Mapa de Polos e Zeros):**
     - Gráfico no plano complexo com eixo horizontal $\sigma = \operatorname{Re}(s)$ e eixo vertical $j\omega = \operatorname{Im}(s)$;
     - Marcação dos **polos** com `×` e dos **zeros** com `○`;
     - Destaque visual do eixo imaginário (fronteira de estabilidade) e da **RDC** (área sombreada à direita do polo mais à direita).

---

## 5. ALERTA CRÍTICO: Inconsistências Encontradas no `Proj5.md`

Na linha 102 do `Proj5.md`, o enunciado traz o aviso:
> *"Obs: possíveis inconsistências na EDO e constantes podem ocorrer."*

Ao verificar rigorosamente a dedução algébrica e as unidades do `Proj5.md`, encontramos **3 inconsistências reais** que costumam deixar qualquer aluno travado achando que errou as contas. Conhecê-las antes de começar vai te poupar horas de frustração:

### Inconsistência 1 — A Equação 3 (Inércia Fluida) tem um fator $A_p$ sobrando

- **Como está escrito no enunciado:**
  $$L_f\frac{dv_f(t)}{dt} + R_f v_f(t) = A_p p_t(t)$$
- **Por que está inconsistente:**
  1. **Análise dimensional:** $L_f [\text{kg/m}^4] \cdot \dot{v}_f [\text{m}^3/\text{s}^2] = \text{N/m}^2 = \text{Pa}$ (pressão), e $R_f [\text{Ns/m}^5] \cdot v_f [\text{m}^3/\text{s}] = \text{Pa}$ (pressão). Já $A_p p_t$ tem unidade de **Força ($\text{N}$)**, e não pressão!
  2. **Compatibilidade algébrica:** Se você usar $A_p p_t$ no lado direito da Eq. 3, **quase nenhuma** das constantes fornecidas ($c_3, c_2, c_1, c_0, d_1$) bate com o enunciado (aparece um $A_p$ extra em $c_2, c_1, c_0$ e $A_p^2$ em $d_1$).
  3. Por outro lado, se a Eq. 3 for escrita na forma física correta:
     $$L_f\frac{dv_f(t)}{dt} + R_f v_f(t) = p_t(t)$$
     então **6 das 7 constantes** do enunciado ($c_5, c_4, c_2, c_1, c_0$ e $d_1$) batem **exatamente, letra por letra**!

### Inconsistência 2 — Erro algébrico na fórmula de $c_3$ (que torna o sistema falsamente instável!)

Mesmo usando a Eq. 3 corrigida ($p_t$ no lado direito), a fórmula de $c_3$ impressa no `Proj5.md` possui um erro de transcrição ao multiplicar $(C_{th} s + H_r)$ pelo polinômio de 4ª ordem $Q(s)$:

- **O que a álgebra correta dá para $q_3$ e $q_2$:**
  - $q_3 = M_p R_f C_f + B_p L_f C_f$
  - $q_2 = M_p + K_p L_f C_f + B_p R_f C_f + A_p^2 L_f$ *(repare que esse mesmo $q_2$ aparece **correto** multiplicando $H_r$ dentro de $c_2$ no enunciado!)*
- **Logo, $c_3 = q_3 H_r + q_2 C_{th}$ deveria ser:**
  $$c_3^{\text{correto}} = (M_p R_f C_f + B_p L_f C_f) H_r + (M_p + K_p L_f C_f + B_p R_f C_f + A_p^2 L_f) C_{th}$$
- **O que está escrito no `Proj5.md`:**
  $$c_3^{\text{enunciado}} = (M_p R_f C_f + B_p L_f C_f \underbrace{+ B_p R_f C_f + A_p^2 L_f}_{\text{termos extras}}) H_r + (\underbrace{M_p L_f C_f}_{\text{faltou } M_p \text{ e } K_p L_f C_f} + B_p R_f C_f + A_p^2 L_f) C_{th}$$

#### Qual o impacto prático desse erro em $c_3$?

| Cenário | Valor de $c_3$ | Polos encontrados | Conclusão de Estabilidade |
| :--- | :---: | :--- | :--- |
| **Fórmulas do `Proj5.md` sem correção** | $0{,}924455$ | $+22{,}27 \pm 34{,}85j$, $-37{,}60 \pm 20{,}32j$, $-0{,}15$ | **Instável** (2 polos no semiplano direito!) |
| **Dedução correta (Eq. 3 $= p_t$ e $c_3$ corrigido)** | $18{,}80258$ | $-11{,}97 \pm 48{,}58j$, $-3{,}36 \pm 35{,}17j$, $-0{,}15$ | **Estável** (todos os 5 polos no semiplano esquerdo, $\text{RDC}: \operatorname{Re}(s) > -0{,}15$) |

> **Perceba o quanto isso é importante:** um sistema físico puramente passivo (massa-mola-amortecedor + tubo acústico com atrito + rede térmica RC sem realimentação ativa) **não pode ser instável**. O único motivo pelo qual os números "crus" do enunciado geram instabilidade é o erro de digitação em $c_3$!

### Inconsistência 3 — Unidade de $K_{term}$ (menor, não altera as contas)

Na Equação 5 ($C_{th}\frac{dT_f}{dt} + H_r T_f = K_{term} v_f$), o lado esquerdo está em **Watts ($\text{W}$)**, mas o enunciado lista $K_{term} = 250\ \text{K/(m}^3\text{/s)}$, o que deixaria o lado direito em **Kelvin ($\text{K}$)**. Para homogeneidade dimensional, a unidade coerente de $K_{term}$ nessa equação é **$\text{W/(m}^3\text{/s)}$** (ou $\text{J/m}^3$, densidade volumétrica de entalpia). Isso não altera os cálculos algébricos nem os valores numéricos, mas vale citar como nota técnica na parte escrita.

### Como lidar com essas inconsistências no seu trabalho?

1. **Não ignore e não copie cegamente as constantes do `Proj5.md`.** O professor colocou a observação da linha 102 exatamente para estimular pensamento crítico durante a dedução.
2. **Na Parte I (escrita):** deduza passo a passo a partir das equações fisicamente consistentes, mostre explicitamente onde o enunciado diverge (Eq. 3 e $c_3$) e apresente o resultado corrigido com justificativa dimensional e algébrica. *(Se puder, vale também confirmar rapidamente com o professor em aula/mensagem — isso mostra domínio do assunto!)*
3. **Na Parte II (código):** como o programa recebe os coeficientes como entrada, você pode rodar o script com os **coeficientes corrigidos** (resultado principal, fisicamente coerente) e, opcionalmente, incluir um pequeno comparativo mostrando como o erro em $c_3$ deslocaria os polos para o semiplano direito.

---

## 6. Resumo / Checklist para começar o desenvolvimento

Antes de escrever o relatório final ou o código, use esta lista para se guiar:

- [ ] **Passo 1:** Escrever a dedução completa da Parte I (das 5 equações fundamentais $\to$ EDO de 4ª ordem em $v_f$ $\to$ EDO de 5ª ordem em $T_f$).
- [ ] **Passo 2:** Documentar as inconsistências detectadas na Eq. 3, em $c_3$ e na unidade de $K_{term}$.
- [ ] **Passo 3:** Aplicar a Transformada de Laplace unilateral (condições iniciais nulas) para obter $H(s)$ literal e calcular os coeficientes numéricos $a_5 \dots a_0$ e $b_1, b_0$.
- [ ] **Passo 4:** Implementar o script computacional genérico (Parte II) que recebe os vetores `b` e `a` e gera:
  - lista de zeros e polos;
  - expressão da RDC/ROC;
  - diagnóstico automático de causalidade e estabilidade BIBO;
  - gráfico do plano $s$ com polos (`×`), zeros (`○`), eixo imaginário e região da RDC hachurada.
- [ ] **Passo 5:** Validar os resultados computacionais contra a intuição física (zero na origem, polo térmico lento em $s = -H_r/C_{th} = -0{,}15$, dois pares oscilatórios amortecidos, sistema causal e estável).
