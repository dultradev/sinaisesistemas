"""
Projeto 5 - Parte II: Recurso Computacional
Sistema de Refrigeracao Criogenica por Pulso de Tubo para Sensores de Satelites Quantum
Disciplina: Sinais e Sistemas | Prof. Artur Passos Dias Lima
Grupo: Leonardo Magalhaes, Marcos Paulo, Rafael Guerra, Rian Dultra e Vinicius Fernandes

Programa generico para analise de Funcoes de Transferencia H(s) = B(s) / A(s)
no dominio de Laplace a partir dos coeficientes polinomiais de entrada (b e a).

Saidas fornecidas:
  1. Analise de causalidade e estabilidade BIBO no dominio s;
  2. Diagrama no plano s (polos, zeros, eixo imaginario e RDC/ROC);
  3. Listagem de polos, zeros e Regiao de Convergencia (RDC/ROC).

Exemplos de uso:
  python Projeto5.py                        # Executa o modelo oficial do Projeto 5 (com Ap)
  python Projeto5.py --comparar             # Inclui comparativo com modelo sem Ap e c3 do enunciado
  python Projeto5.py --custom               # Entrada interativa de coeficientes b e a quaisquer
  python Projeto5.py --b 1 --a 1 3 2        # Entrada generica via linha de comando
  python Projeto5.py --salvar --no-show     # Salva graficos em images/ sem abrir janela
"""

import argparse
import os
import numpy as np
import matplotlib.pyplot as plt


# =============================================================================
# 1. COEFICIENTES DO PROJETO 5 (ALINHADOS COM ParteEscritaProj5.md)
# =============================================================================
# Formato em ordem decrescente de potencias de s:
#   b = [b_m, ..., b_1, b_0]
#   a = [a_n, ..., a_1, a_0]

# Modelo Oficial Adotado (validado com o professor: Eq. 3 com Ap*p_t)
B_OFICIAL = [3.125, 0.0]
A_OFICIAL = [0.0048, 0.14792, 7.40258, 149.407075, 772.245, 112.5]

# Referencia Analitica (Eq. 3 sem Ap, demonstrando divergencia analitica; tambem estavel)
B_SEM_AP = [62.5, 0.0]
A_SEM_AP = [0.0048, 0.14792, 18.80258, 227.117075, 15033.645, 2250.0]

# Constantes do enunciado sem correcao de c3 (ilustra falsa instabilidade por erro em c3)
B_ENUNCIADO = [62.5, 0.0]
A_ENUNCIADO = [0.0048, 0.14792, 0.924455, 227.117075, 15033.645, 2250.0]


# =============================================================================
# 2. FUNCOES AUXILIARES E NUCLEO DE ANALISE NO DOMINIO s
# =============================================================================
def limpar_coeficientes(coeffs, tol=1e-12):
    """Remove zeros a esquerda para determinar corretamente o grau do polinomio."""
    arr = np.asarray(coeffs, dtype=float).ravel()
    if arr.size == 0:
        raise ValueError("O vetor de coeficientes nao pode ser vazio.")
    idx = np.flatnonzero(np.abs(arr) > tol)
    if idx.size == 0:
        return np.array([0.0])
    return arr[idx[0]:]


def formatar_complexo(z, casas=4, tol=1e-9):
    """Formata numero complexo para exibicao legivel."""
    re = 0.0 if abs(z.real) < tol else z.real
    im = 0.0 if abs(z.imag) < tol else z.imag
    if im == 0.0:
        return f"{re:+.{casas}f}" if re != 0.0 else f"{0.0:.{casas}f}"
    sinal = "+" if im > 0 else "-"
    return f"{re:+.{casas}f} {sinal} {abs(im):.{casas}f}j"


def analisar_sistema(b, a, nome="Sistema LTI", tol=1e-9):
    """
    Analisa uma funcao de transferencia racional H(s) = B(s) / A(s):
      - Calcula graus (m, n), zeros e polos;
      - Determina causalidade (condicao de sistema proprio m <= n + RDC a direita);
      - Determina Regiao de Convergencia (RDC/ROC) causal;
      - Classifica estabilidade BIBO no dominio s.
    """
    b_clean = limpar_coeficientes(b)
    a_clean = limpar_coeficientes(a)

    if np.all(np.abs(a_clean) <= tol):
        raise ValueError("O polinomio denominador A(s) nao pode ser identicamente nulo.")

    m = 0 if (b_clean.size == 1 and abs(b_clean[0]) <= tol) else b_clean.size - 1
    n = a_clean.size - 1

    zeros = np.roots(b_clean) if m > 0 else np.array([], dtype=complex)
    polos = np.roots(a_clean) if n > 0 else np.array([], dtype=complex)

    # Ordena polos e zeros da maior parte real para a menor (polo dominante primeiro)
    if polos.size > 0:
        ordem_p = np.lexsort((-np.abs(polos.imag), -polos.real))
        polos = polos[ordem_p]
    if zeros.size > 0:
        ordem_z = np.lexsort((-np.abs(zeros.imag), -zeros.real))
        zeros = zeros[ordem_z]

    # 1) Analise de Causalidade
    if m < n:
        causal = True
        tipo_proprio = "Estritamente proprio (m < n)"
        causalidade_txt = "CAUSAL (fisicamente realizavel; grau do numerador menor que o denominador)"
    elif m == n:
        causal = True
        tipo_proprio = "Proprio (m = n)"
        causalidade_txt = "CAUSAL (fisicamente realizavel; possui termo de transmissao direta)"
    else:
        causal = False
        tipo_proprio = "Improprio (m > n)"
        causalidade_txt = "NAO CAUSAL / IMPROPRIO (m > n; requer derivacao pura da entrada)"

    # 2) Regiao de Convergencia (RDC / ROC) para o sistema causal
    if not causal:
        sigma_max = float(np.max(polos.real)) if polos.size > 0 else None
        rdc_txt = "Nao aplicavel como sistema LTI causal (H(s) impropria)"
        inclui_jw = False
    elif polos.size == 0:
        sigma_max = None
        rdc_txt = "Todo o plano s (s em C)"
        inclui_jw = True
    else:
        sigma_max = float(np.max(polos.real))
        rdc_txt = f"Re(s) > {sigma_max:.4f}"
        inclui_jw = sigma_max < -tol

    # 3) Analise de Estabilidade BIBO no dominio s
    if not causal:
        estavel_bibo = False
        status_estab = "INSTAVEL (sistema improprio)"
        justificativa_estab = "Como m > n, H(s) diverge para altas frequencias e nao e BIBO-estavel."
    elif polos.size == 0:
        estavel_bibo = True
        status_estab = "ESTAVEL (BIBO)"
        justificativa_estab = "Ganho estatico constante sem polos finitos; RDC inclui o eixo jw."
    else:
        re_polos = polos.real
        if np.all(re_polos < -tol):
            estavel_bibo = True
            status_estab = "ESTAVEL (BIBO)"
            justificativa_estab = (
                f"Todos os {n} polos estao estritamente no Semiplano Esquerdo (Re(p_i) < 0). "
                f"A RDC causal ({rdc_txt}) inclui o eixo imaginario jw (Re(s) = 0)."
            )
        elif np.any(re_polos > tol):
            estavel_bibo = False
            qtd_spd = int(np.sum(re_polos > tol))
            status_estab = "INSTAVEL"
            justificativa_estab = (
                f"Ha {qtd_spd} polo(s) no Semiplano Direito (Re(p_i) > 0, max = {sigma_max:+.4f}). "
                f"A RDC causal ({rdc_txt}) NAO inclui o eixo imaginario jw."
            )
        else:
            # Polos sobre o eixo imaginario (Re ~ 0) e nenhum no SPD: verificar multiplicidade
            polos_jw = polos[np.abs(re_polos) <= tol]
            repetido = False
            for i in range(polos_jw.size):
                for j in range(i + 1, polos_jw.size):
                    if abs(polos_jw[i] - polos_jw[j]) < 1e-5:
                        repetido = True
            estavel_bibo = False
            if repetido:
                status_estab = "INSTAVEL"
                justificativa_estab = "Ha polos repetidos sobre o eixo imaginario jw (crescimento polinomial)."
            else:
                status_estab = "MARGINALMENTE ESTAVEL (nao BIBO-estavel)"
                justificativa_estab = (
                    "Ha polo(s) simples sobre o eixo imaginario jw e nenhum no SPD. "
                    "A RDC aberta Re(s) > 0 nao inclui o eixo jw."
                )

    return {
        "nome": nome,
        "b": b_clean,
        "a": a_clean,
        "m": m,
        "n": n,
        "zeros": zeros,
        "polos": polos,
        "causal": causal,
        "tipo_proprio": tipo_proprio,
        "causalidade_txt": causalidade_txt,
        "sigma_max": sigma_max,
        "rdc_txt": rdc_txt,
        "inclui_jw": inclui_jw,
        "estavel_bibo": estavel_bibo,
        "status_estab": status_estab,
        "justificativa_estab": justificativa_estab,
    }


def imprimir_relatorio(res):
    """Exibe no terminal o relatorio completo da analise no dominio s."""
    sep = "=" * 78
    print(f"\n{sep}")
    print(f" ANALISE NO DOMINIO DE LAPLACE (s) - {res['nome']}")
    print(sep)
    print(f" Numerador b (grau m = {res['m']}):   {res['b'].tolist()}")
    print(f" Denominador a (grau n = {res['n']}): {res['a'].tolist()}")

    print("\n[1] ZEROS FINITOS (raizes do numerador B(s) = 0):")
    if res["zeros"].size == 0:
        print("   Nenhum zero finito.")
    else:
        for i, z in enumerate(res["zeros"], start=1):
            print(f"   z{i} = {formatar_complexo(z)}")

    print("\n[2] POLOS (raizes do denominador A(s) = 0):")
    if res["polos"].size == 0:
        print("   Nenhum polo finito.")
    else:
        for i, p in enumerate(res["polos"], start=1):
            regiao = "SPE (Re < 0)" if p.real < -1e-9 else ("SPD (Re > 0)" if p.real > 1e-9 else "Eixo jw")
            print(f"   p{i} = {formatar_complexo(p):<22} [{regiao}]")

    print("\n[3] REGIAO DE CONVERGENCIA (RDC / ROC):")
    print(f"   RDC (sistema causal): {res['rdc_txt']}")
    print(f"   Inclui eixo imaginario jw (Re(s) = 0)? {'SIM' if res['inclui_jw'] else 'NAO'}")

    print("\n[4] CAUSALIDADE E ESTABILIDADE NO DOMINIO s:")
    print(f"   Classificacao: {res['tipo_proprio']}")
    print(f"   Causalidade:   {res['causalidade_txt']}")
    print(f"   Estabilidade:  {res['status_estab']}")
    print(f"   Justificativa: {res['justificativa_estab']}")
    print(sep)


# =============================================================================
# 3. VISUALIZACAO: DIAGRAMA NO PLANO s
# =============================================================================
def _desenhar_eixo_plano_s(ax, res, xlim, ylim, titulo, anotar_pontos=True, exibir_legenda=True):
    """Desenha um painel do plano complexo s com polos, zeros, eixo jw e RDC."""
    x_min, x_max = xlim
    y_min, y_max = ylim

    # Fundo suave separando SPE e SPD
    ax.axvspan(x_min, 0, color="#0f172a", alpha=0.04, zorder=0)
    ax.axvspan(0, x_max, color="#ef4444", alpha=0.05, zorder=0)

    # Regiao de Convergencia (RDC / ROC)
    if res["causal"] and res["sigma_max"] is not None:
        cor_rdc = "#10b981" if res["estavel_bibo"] else "#ef4444"
        x_ini = max(x_min, res["sigma_max"])
        if x_ini < x_max:
            ax.axvspan(
                x_ini, x_max,
                facecolor=cor_rdc, alpha=0.14,
                hatch="///", edgecolor=cor_rdc, linewidth=0.0,
                label=f"RDC: {res['rdc_txt']}",
                zorder=1,
            )
        ax.axvline(
            res["sigma_max"], color=cor_rdc, linestyle="--", linewidth=1.8,
            label=f"Fronteira RDC (sigma = {res['sigma_max']:.2f})",
            zorder=2,
        )

    # Eixos Real e Imaginario
    ax.axhline(0, color="#475569", linewidth=1.1, zorder=2)
    ax.axvline(0, color="#0284c7", linewidth=1.6, linestyle="-", zorder=2, label="Eixo imaginario jw")

    # Polos (x)
    if res["polos"].size > 0:
        polos_est = res["polos"][res["polos"].real < -1e-9]
        polos_inst = res["polos"][res["polos"].real >= -1e-9]
        if polos_est.size > 0:
            ax.scatter(
                polos_est.real, polos_est.imag,
                marker="x", s=110, linewidths=2.6, color="#dc2626",
                label="Polos no SPE (x)", zorder=5,
            )
        if polos_inst.size > 0:
            ax.scatter(
                polos_inst.real, polos_inst.imag,
                marker="x", s=130, linewidths=3.0, color="#991b1b",
                label="Polos no SPD / jw (x)", zorder=6,
            )

    # Zeros (o)
    if res["zeros"].size > 0:
        ax.scatter(
            res["zeros"].real, res["zeros"].imag,
            marker="o", s=110, facecolors="white", edgecolors="#0284c7", linewidths=2.4,
            label="Zeros (o)", zorder=6,
        )

    # Anotacoes legiveis dos pontos dentro da janela visivel
    if anotar_pontos:
        for i, p in enumerate(res["polos"], start=1):
            if x_min <= p.real <= x_max and y_min <= p.imag <= y_max:
                dx = -10 if p.real < -0.5 else -12
                dy = 9 if p.imag >= 0 else -15
                ha = "right" if p.real < -0.5 else "right"
                ax.annotate(
                    f"p{i} ({formatar_complexo(p, 2)})",
                    xy=(p.real, p.imag),
                    xytext=(dx, dy),
                    textcoords="offset points",
                    fontsize=8.5,
                    fontweight="bold",
                    color="#7f1d1d",
                    ha=ha,
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#fca5a5", alpha=0.88),
                    zorder=7,
                )
        for i, z in enumerate(res["zeros"], start=1):
            if x_min <= z.real <= x_max and y_min <= z.imag <= y_max:
                ax.annotate(
                    f"z{i} ({formatar_complexo(z, 2)})",
                    xy=(z.real, z.imag),
                    xytext=(10, 10),
                    textcoords="offset points",
                    fontsize=8.5,
                    fontweight="bold",
                    color="#0369a1",
                    ha="left",
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#7dd3fc", alpha=0.88),
                    zorder=7,
                )

    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)
    ax.set_title(titulo, fontsize=11.5, fontweight="bold", pad=8)
    ax.set_xlabel("Parte Real  $\\sigma = \\mathrm{Re}(s)$  (rad/s)", fontsize=10)
    ax.set_ylabel("Parte Imaginaria  $j\\omega = \\mathrm{Im}(s)$  (rad/s)", fontsize=10)
    ax.grid(True, linestyle=":", alpha=0.55)
    if exibir_legenda:
        ax.legend(loc="lower left", fontsize=8, framealpha=0.92)


def plotar_plano_s(res, salvar_em=None, exibir=True):
    """
    Traca o diagrama no plano s com dois paineis:
      - Esquerda: visao completa de todos os polos, zeros e RDC;
      - Direita: ampliacao na regiao da origem / polo dominante (quando util).
    """
    pontos = np.concatenate([res["polos"], res["zeros"]]) if (res["polos"].size + res["zeros"].size) > 0 else np.array([0.0 + 0.0j])
    min_re = min(float(np.min(pontos.real)), -1.0)
    max_re = max(float(np.max(pontos.real)), 1.0)
    max_im = max(float(np.max(np.abs(pontos.imag))), 1.0)

    margem_x = max(2.5, 0.25 * (max_re - min_re))
    margem_y = max(2.5, 0.20 * max_im)
    xlim_full = (min_re - margem_x, max_re + margem_x)
    ylim_full = (-max_im - margem_y, max_im + margem_y)

    # Verifica se vale a pena exibir painel de zoom proximo a origem
    usar_zoom = (
        res["sigma_max"] is not None
        and abs(res["sigma_max"]) < 0.15 * max(abs(min_re), max_im)
    )

    if usar_zoom:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.8), gridspec_kw={"width_ratios": [1.35, 1.0]})
        _desenhar_eixo_plano_s(ax1, res, xlim_full, ylim_full, "Plano s Completo (Todos os Polos e Zeros)")

        raio_z = max(0.6, 4.5 * abs(res["sigma_max"]))
        _desenhar_eixo_plano_s(
            ax2, res,
            (-raio_z, raio_z), (-raio_z, raio_z),
            "Ampliacao na Origem (Polo Dominante e Fronteira da RDC)",
        )
    else:
        fig, ax1 = plt.subplots(1, 1, figsize=(8.5, 6.0))
        _desenhar_eixo_plano_s(ax1, res, xlim_full, ylim_full, "Diagrama no Plano s")

    cor_titulo = "#047857" if res["estavel_bibo"] else "#b91c1c"
    fig.suptitle(
        f"{res['nome']}  |  {res['tipo_proprio']}  |  {res['status_estab']}  |  RDC: {res['rdc_txt']}",
        fontsize=12.5, fontweight="bold", color=cor_titulo, y=0.98,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.94])

    if salvar_em:
        os.makedirs(os.path.dirname(salvar_em) or ".", exist_ok=True)
        fig.savefig(salvar_em, dpi=180, bbox_inches="tight")
        print(f"[OK] Grafico salvo em: {salvar_em}")

    if exibir:
        plt.show()
    else:
        plt.close(fig)


def plotar_comparativo(res_oficial, res_sem_ap, res_enunciado, salvar_em=None, exibir=True):
    """Gera figura comparativa entre os 3 cenarios discutidos na Parte I."""
    fig, axes = plt.subplots(1, 3, figsize=(16.5, 5.4))
    configs = [
        (axes[0], res_oficial, (-22, 8), (-42, 42), "1) Oficial Adotado (Eq. 3 com Ap)\nESTAVEL | RDC: Re(s) > -0,15"),
        (axes[1], res_sem_ap, (-20, 8), (-56, 56), "2) Referencia Analitica (Eq. 3 sem Ap)\nESTAVEL | RDC: Re(s) > -0,15"),
        (axes[2], res_enunciado, (-45, 32), (-45, 45), "3) Enunciado s/ Correcao (c3 = 0,924)\nINSTAVEL | RDC: Re(s) > +22,27"),
    ]
    for ax, res, xl, yl, tit in configs:
        _desenhar_eixo_plano_s(ax, res, xl, yl, tit, anotar_pontos=False, exibir_legenda=False)

    # Legenda unificada na parte inferior para nao obstruir nenhum polo
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    handles = [
        Line2D([0], [0], marker="x", color="none", markeredgecolor="#dc2626", markeredgewidth=2.5, markersize=9, label="Polos no SPE (x)"),
        Line2D([0], [0], marker="x", color="none", markeredgecolor="#991b1b", markeredgewidth=2.8, markersize=10, label="Polos no SPD (x)"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor="white", markeredgecolor="#0284c7", markeredgewidth=2.2, markersize=9, label="Zero na origem (o)"),
        Line2D([0], [0], color="#0284c7", linewidth=1.8, label="Eixo imaginario jw"),
        Patch(facecolor="#10b981", alpha=0.22, edgecolor="#10b981", hatch="///", label="RDC Estavel (inclui jw)"),
        Patch(facecolor="#ef4444", alpha=0.22, edgecolor="#ef4444", hatch="///", label="RDC Instavel (nao inclui jw)"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=6, fontsize=8.8, frameon=True, framealpha=0.95, bbox_to_anchor=(0.5, 0.01))

    fig.suptitle(
        "Projeto 5 - Comparativo no Plano s: Modelo Oficial vs. Divergencias Analiticas",
        fontsize=13, fontweight="bold", y=0.98,
    )
    plt.tight_layout(rect=[0, 0.08, 1, 0.93])

    if salvar_em:
        os.makedirs(os.path.dirname(salvar_em) or ".", exist_ok=True)
        fig.savefig(salvar_em, dpi=180, bbox_inches="tight")
        print(f"[OK] Grafico comparativo salvo em: {salvar_em}")

    if exibir:
        plt.show()
    else:
        plt.close(fig)


# =============================================================================
# 4. INTERFACE DE ENTRADA (CLI / INTERATIVA)
# =============================================================================
def ler_coeficientes_interativo():
    """Permite ao usuario digitar coeficientes arbitrarios b e a no terminal."""
    print("\n--- Entrada Generica de H(s) = B(s) / A(s) ---")
    print("Digite os coeficientes em ordem DECRESCENTE de potencias de s, separados por espaco.")
    print("Exemplo para H(s) = 3.125s / (0.0048s^5 + ... + 112.5):")
    print("  b: 3.125 0")
    print("  a: 0.0048 0.14792 7.40258 149.407075 772.245 112.5\n")
    b = [float(x.replace(",", ".")) for x in input("Coeficientes do numerador b: ").strip().split()]
    a = [float(x.replace(",", ".")) for x in input("Coeficientes do denominador a: ").strip().split()]
    return b, a


def main():
    parser = argparse.ArgumentParser(
        description="Projeto 5 (Parte II) - Analise de Causalidade, Estabilidade, Polos, Zeros e RDC no Plano s."
    )
    parser.add_argument("--b", nargs="+", type=float, help="Coeficientes do numerador B(s) em ordem decrescente de s.")
    parser.add_argument("--a", nargs="+", type=float, help="Coeficientes do denominador A(s) em ordem decrescente de s.")
    parser.add_argument("--custom", action="store_true", help="Solicita os coeficientes b e a interativamente.")
    parser.add_argument("--comparar", action="store_true", help="Inclui comparativo com o modelo sem Ap e c3 do enunciado.")
    parser.add_argument("--salvar", action="store_true", help="Salva os graficos em PNG na pasta images/.")
    parser.add_argument("--no-show", action="store_true", help="Nao abre janela grafica (ideal para execucao em lote).")
    args = parser.parse_args()

    exibir = not args.no_show

    if args.custom:
        b, a = ler_coeficientes_interativo()
        res = analisar_sistema(b, a, nome="Sistema Personalizado H(s)")
        imprimir_relatorio(res)
        plotar_plano_s(res, salvar_em="images/plano_s_custom.png" if args.salvar else None, exibir=exibir)
        return

    if args.b is not None and args.a is not None:
        res = analisar_sistema(args.b, args.a, nome="Sistema via Linha de Comando H(s)")
        imprimir_relatorio(res)
        plotar_plano_s(res, salvar_em="images/plano_s_cli.png" if args.salvar else None, exibir=exibir)
        return

    # Padrao: Modelo Oficial do Projeto 5 (Eq. 3 com Ap, validado com o professor)
    res_oficial = analisar_sistema(
        B_OFICIAL, A_OFICIAL,
        nome="Projeto 5 - Refrigerador por Pulso de Tubo (Modelo Oficial com Ap)",
    )
    imprimir_relatorio(res_oficial)
    plotar_plano_s(
        res_oficial,
        salvar_em="images/plano_s_proj5.png" if args.salvar else None,
        exibir=exibir,
    )

    if args.comparar:
        res_sem_ap = analisar_sistema(
            B_SEM_AP, A_SEM_AP,
            nome="Projeto 5 - Referencia Analitica (Eq. 3 sem Ap)",
        )
        res_enunciado = analisar_sistema(
            B_ENUNCIADO, A_ENUNCIADO,
            nome="Projeto 5 - Enunciado sem Correcao de c3",
        )
        imprimir_relatorio(res_sem_ap)
        imprimir_relatorio(res_enunciado)
        plotar_comparativo(
            res_oficial, res_sem_ap, res_enunciado,
            salvar_em="images/plano_s_comparativo.png" if args.salvar else None,
            exibir=exibir,
        )


if __name__ == "__main__":
    main()
