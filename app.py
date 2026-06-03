import streamlit as st
import numpy as np
import plotly.graph_objects as go
from scipy import stats

st.set_page_config(
    page_title="Finanzas Cuantitativas 2 | Tutoría 4",
    page_icon="📐",
    layout="wide"
)

st.markdown("""
<style>
    .def-box {
        background: #0e1117;
        border-left: 4px solid #e63946;
        padding: 14px 18px;
        border-radius: 0 8px 8px 0;
        margin: 10px 0 16px 0;
    }
    .teo-box {
        background: #0e1117;
        border-left: 4px solid #2196F3;
        padding: 14px 18px;
        border-radius: 0 8px 8px 0;
        margin: 10px 0 16px 0;
    }
    .prop-box {
        background: #0e1117;
        border-left: 4px solid #4CAF50;
        padding: 14px 18px;
        border-radius: 0 8px 8px 0;
        margin: 10px 0 16px 0;
    }
    .obs-box {
        background: #1a1a2e;
        border-left: 4px solid #FF9800;
        padding: 14px 18px;
        border-radius: 0 8px 8px 0;
        margin: 10px 0 16px 0;
    }
    .ejemplo-box {
        background: #0d1f0d;
        border-left: 4px solid #66BB6A;
        padding: 14px 18px;
        border-radius: 0 8px 8px 0;
        margin: 10px 0 16px 0;
    }
    .paso-box {
        background: #12121f;
        border-left: 4px solid #9C27B0;
        padding: 14px 18px;
        border-radius: 0 8px 8px 0;
        margin: 10px 0 16px 0;
    }
    .cor-box {
        background: #0e1117;
        border-left: 4px solid #00BCD4;
        padding: 14px 18px;
        border-radius: 0 8px 8px 0;
        margin: 10px 0 16px 0;
    }
    .label-def  { color:#e63946; font-weight:700; font-size:0.8rem; letter-spacing:1px; text-transform:uppercase; }
    .label-teo  { color:#2196F3; font-weight:700; font-size:0.8rem; letter-spacing:1px; text-transform:uppercase; }
    .label-prop { color:#4CAF50; font-weight:700; font-size:0.8rem; letter-spacing:1px; text-transform:uppercase; }
    .label-obs  { color:#FF9800; font-weight:700; font-size:0.8rem; letter-spacing:1px; text-transform:uppercase; }
    .label-ej   { color:#66BB6A; font-weight:700; font-size:0.8rem; letter-spacing:1px; text-transform:uppercase; }
    .label-paso { color:#CE93D8; font-weight:700; font-size:0.8rem; letter-spacing:1px; text-transform:uppercase; }
    .label-cor  { color:#00BCD4; font-weight:700; font-size:0.8rem; letter-spacing:1px; text-transform:uppercase; }
    .section-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #e0e0e0;
        border-bottom: 1px solid #333;
        padding-bottom: 6px;
        margin: 24px 0 12px 0;
    }
</style>
""", unsafe_allow_html=True)

def section(titulo):
    st.markdown(f'<div class="section-title">{titulo}</div>', unsafe_allow_html=True)

PLOTLY_LAYOUT = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font_color='white',
    margin=dict(l=0, r=0, t=40, b=0),
    legend=dict(font=dict(color='white')),
)

def apply_grid(fig):
    fig.update_xaxes(gridcolor='#2a2a2a')
    fig.update_yaxes(gridcolor='#2a2a2a')

# ═══════════════════════════════════════════════════════════════════════════
# PESTAÑAS PRINCIPALES
# ═══════════════════════════════════════════════════════════════════════════
tabs = st.tabs([
    "📐 Distribuciones t y F",
    "🗺️ Esquema General de Estimación",
    "📊 Distribuciones Muestrales",
    "🎯 Propiedades de Estimadores",
    "📝 Ejercicio Integrador",
])

# ═══════════════════════════════════════════════════════════════════════════
# PESTAÑA 1 — DISTRIBUCIONES t y F
# ═══════════════════════════════════════════════════════════════════════════
with tabs[0]:
    st.markdown("## Distribuciones t-Student y F")
    st.markdown(
        "Antes de comenzar con la estimación estadística, el profesor presenta estas dos distribuciones "
        "fundamentales. Surgen de manera **natural** como distribuciones de estadísticos muestrales "
        "construidos a partir de poblaciones normales."
    )

    teoria_t, visual_t = st.tabs(["📖 Teoría", "🎮 Visualización interactiva"])

    with teoria_t:

        section("0 · Flash Card previa — Distribución chi-cuadrado")
        st.markdown('<div class="teo-box"><span class="label-teo">Teorema (Flash Card)</span>', unsafe_allow_html=True)
        st.markdown("Sean $X_1 \\sim \\chi^2[m]$ y $X_2 \\sim \\chi^2[n]$, **independientes**. Entonces:")
        st.latex(r"X_1 + X_2 \;\sim\; \chi^2[m+n]")
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown(
            "Este resultado de aditividad de la $\\chi^2$ es el punto de partida "
            "para construir las distribuciones $t$ y $F$."
        )

        section("1 · Distribución t-Student")

        st.markdown('<div class="def-box"><span class="label-def">Definición 1 (por densidad)</span>', unsafe_allow_html=True)
        st.markdown(
            "Se dice que $X$ tiene distribución **$t$-Student** con $\\nu > 0$ grados de libertad "
            "($X \\sim t[\\nu]$) si su función de densidad es:"
        )
        st.latex(r"f(x) = c\left(1 + \frac{x^2}{\nu}\right)^{-\frac{\nu+1}{2}}, \qquad \forall\, x \in \mathbb{R}")
        st.markdown("donde la constante de normalización es:")
        st.latex(r"c = \frac{\Gamma\!\left(\dfrac{\nu+1}{2}\right)}{\sqrt{\nu\,\pi}\;\Gamma\!\left(\dfrac{\nu}{2}\right)}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="prop-box"><span class="label-prop">Propiedades (Flash Card)</span>', unsafe_allow_html=True)
        st.markdown("Sea $X \\sim t[\\nu]$. Entonces:")
        st.markdown("**i)** $\\text{Sop}(X) = \\mathbb{R}$")
        st.markdown("**ii)** $f(x) = f(-x)$ para todo $x \\in \\mathbb{R}$ — la densidad es **simétrica** respecto al origen.")
        st.markdown("**iii)** $E[X] = 0$ — media cero (consecuencia de la simetría).")
        st.markdown("**iv)** $f(0) > f(x)$ para todo $x \\in \\mathbb{R}$ — el máximo de la densidad se alcanza en $x=0$.")
        st.markdown("**v)** Tiene **colas más anchas** que la normal para $\\nu$ pequeño.")
        st.markdown("**vi)** Cuando $\\nu \\to \\infty$, la $t[\\nu]$ **converge a la normal estándar**:")
        st.latex(r"\lim_{\nu\to\infty} P(X_\nu \leq a) = P(Z \leq a), \qquad \forall\,a\in\mathbb{R},\; Z\sim\mathcal{N}(0,1)")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="def-box"><span class="label-def">Definición 2 (construcción)</span>', unsafe_allow_html=True)
        st.markdown("$X$ tiene distribución $t[\\nu]$ si puede escribirse como:")
        st.latex(r"X = \frac{Z}{\sqrt{W/\nu}}")
        st.markdown("donde:")
        st.markdown("- $Z \\sim \\mathcal{N}(0,1)$")
        st.markdown("- $W \\sim \\chi^2[\\nu]$")
        st.markdown("- $Z$ y $W$ son **independientes**")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="obs-box"><span class="label-obs">Observación clave</span>', unsafe_allow_html=True)
        st.markdown(
            "La Definición 2 es la más útil en estadística. Cuando construimos estadísticos muestrales "
            "de poblaciones normales, típicamente obtenemos un cociente de esta forma: "
            "una normal estándar en el numerador y la raíz de una $\\chi^2$ normalizada en el denominador."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="ejemplo-box"><span class="label-ej">Ejercicio resuelto</span>', unsafe_allow_html=True)
        st.markdown(
            "Sean $(Z_1, Z_2, Z_3)$ independientes con $Z_j \\sim \\mathcal{N}(0,1)$. "
            "Hallar la distribución de:"
        )
        st.latex(r"Y = \frac{\sqrt{2}\;Z_1}{\sqrt{Z_2^2 + Z_3^2}}")
        with st.expander("Ver solución completa"):
            st.markdown("**Paso 1.** Identificar $W = Z_2^2 + Z_3^2$.")
            st.latex(r"Z_2^2 \sim \chi^2[1], \quad Z_3^2 \sim \chi^2[1] \quad \Rightarrow \quad W = Z_2^2 + Z_3^2 \;\sim\; \chi^2[2]")
            st.markdown("**Paso 2.** Reescribir $Y$ en la forma de la Definición 2.")
            st.latex(r"Y = \frac{\sqrt{2}\;Z_1}{\sqrt{Z_2^2+Z_3^2}} = \frac{Z_1}{\sqrt{W/2}}")
            st.markdown("**Paso 3.** Verificar independencia usando el Teorema de funciones independientes:")
            st.latex(r"Z_1 = g_1(Z_1) \quad \text{y} \quad W = g_2(Z_2, Z_3) \quad \Rightarrow \quad Z_1 \perp W")
            st.markdown("**Conclusión.** Por la Definición 2 con $\\nu = 2$:")
            st.latex(r"Y = \frac{Z_1}{\sqrt{W/2}} \;\sim\; t[2]")
            st.markdown(
                "> **Nota:** por simetría de la $t$, $P(Y < 0) = 0.5$, "
                "lo que se puede verificar usando la independencia de $Z_1$ y $W$."
            )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="teo-box"><span class="label-teo">Teorema (Flash Card) — Independencia de funciones</span>', unsafe_allow_html=True)
        st.markdown(
            "Si $(X_1, X_2, \\ldots, X_N)$ son **independientes**, y definimos:"
        )
        st.latex(r"Y_1 = g_1(X_1, \ldots, X_p), \quad Y_2 = g_2(X_{p+1}, \ldots, X_{p+k}), \quad Y_3 = g_3(X_{p+k+1}, \ldots, X_q)")
        st.markdown("con subconjuntos disjuntos de índices. Entonces $Y_1$, $Y_2$, $Y_3$ son **independientes**.")
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("> Funciones de **subconjuntos disjuntos** de variables independientes son independientes entre sí.")

        section("2 · Distribución F")

        st.markdown('<div class="def-box"><span class="label-def">Definición (Flash Card)</span>', unsafe_allow_html=True)
        st.markdown("Se dice que $X \\sim F[m,n]$ ($m > 0$, $n > 0$ grados de libertad) si:")
        st.latex(r"X = \frac{V/m}{W/n}")
        st.markdown("donde:")
        st.markdown("- $V \\sim \\chi^2[m]$")
        st.markdown("- $W \\sim \\chi^2[n]$")
        st.markdown("- $V$ y $W$ son **independientes**")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="prop-box"><span class="label-prop">Propiedades (Flash Card)</span>', unsafe_allow_html=True)
        st.markdown("Sea $X \\sim F[m,n]$. Entonces:")
        st.markdown("**i)** $\\text{Sop}(X) = ]0, +\\infty[$")
        st.markdown("**ii)** $E[X] = \\dfrac{n}{n-2}$ si $n > 2$")
        st.markdown("**iii)**")
        st.latex(r"\lim_{n\to\infty} E[X] = \lim_{n\to\infty} \frac{n}{n-2} = \lim_{n\to\infty} \frac{1}{1-2/n} = 1")
        st.markdown("</div>", unsafe_allow_html=True)

        section("3 · Teorema de relaciones entre distribuciones")

        st.markdown('<div class="teo-box"><span class="label-teo">Teorema 2 — Relaciones de distribuciones</span>', unsafe_allow_html=True)
        st.markdown("**i)** Si $X_j \\sim G(\\alpha_j, \\beta_j)$, $j=1,2$, independientes:")
        st.latex(r"\frac{\alpha_2\,\beta_1\,X_1}{\alpha_1\,\beta_2\,X_2} \;\sim\; F[2\alpha_1,\, 2\alpha_2]")
        st.markdown("**ii)** (Flash Card) Si $Z_1 \\sim \\mathcal{N}(0,1)$:")
        st.latex(r"Z_1^2 \;\sim\; \chi^2[1]")
        st.markdown("**iii)** Si $X \\sim \\text{Beta}(\\alpha, \\beta)$:")
        st.latex(r"\frac{\beta\,X}{\alpha(1-X)} \;\sim\; F[2\alpha,\, 2\beta]")
        st.markdown("**iv)** Si $X \\sim F[m,n]$:")
        st.latex(r"\frac{(m/n)\,X}{1+(m/n)\,X} \;\sim\; \text{Beta}\!\left[\frac{m}{2},\,\frac{n}{2}\right]")
        st.markdown("</div>", unsafe_allow_html=True)

        section("4 · Flash Card — Suma de normales independientes")

        st.markdown('<div class="teo-box"><span class="label-teo">Teorema (Flash Card)</span>', unsafe_allow_html=True)
        st.markdown(
            "Si $X_1 \\sim \\mathcal{N}(\\mu_1, \\sigma_1^2)$ y $X_2 \\sim \\mathcal{N}(\\mu_2, \\sigma_2^2)$ **independientes**:"
        )
        st.latex(r"X_1 + X_2 \;\sim\; \mathcal{N}(\mu_1 + \mu_2,\;\sigma_1^2 + \sigma_2^2)")
        st.markdown("**Demostración** (vía función generatriz de momentos):")
        st.latex(r"m_Y(t) = E\!\left[e^{(X_1+X_2)t}\right] = E\!\left[e^{X_1 t}\right] \cdot E\!\left[e^{X_2 t}\right]")
        st.latex(r"= e^{\mu_1 t + \frac{1}{2}\sigma_1^2 t^2} \cdot e^{\mu_2 t + \frac{1}{2}\sigma_2^2 t^2} = e^{(\mu_1+\mu_2)t + \frac{1}{2}(\sigma_1^2+\sigma_2^2)t^2}")
        st.markdown(
            "Esta es la MGF de una $\\mathcal{N}(\\mu_1+\\mu_2,\\, \\sigma_1^2+\\sigma_2^2)$. "
            "Por unicidad de la MGF: $Y \\sim \\mathcal{N}(\\mu_1+\\mu_2, \\sigma_1^2+\\sigma_2^2)$. $\\blacksquare$"
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="obs-box"><span class="label-obs">Observación</span>', unsafe_allow_html=True)
        st.markdown(
            "Si $(X_1, X_2)$ son conjuntamente normales (no necesariamente independientes), "
            "la suma $X_1 + X_2$ sigue siendo normal, pero la varianza es "
            "$\\sigma_1^2 + \\sigma_2^2 + 2\\,\\text{Cov}(X_1, X_2)$."
        )
        st.markdown("</div>", unsafe_allow_html=True)

    # ── VISUALIZACIÓN ────────────────────────────────────────────────────────
    with visual_t:
        st.markdown("## Visualizaciones interactivas")

        vis1, vis2, vis3 = st.tabs([
            "t-Student vs Normal",
            "Densidad F[m,n]",
            "Construcción simulada de la t",
        ])

        with vis1:
            st.markdown("### Convergencia de la t[nu] a la N(0,1)")
            st.markdown(
                "La propiedad vi) dice que conforme $\\nu \\to \\infty$, la $t[\\nu]$ converge a la normal estándar. "
                "Aquí puedes verlo directamente."
            )
            nu_val = st.slider("Grados de libertad", min_value=1, max_value=60, value=5, step=1, key="nu_vis1")

            x = np.linspace(-5, 5, 500)
            y_t = stats.t.pdf(x, df=nu_val)
            y_z = stats.norm.pdf(x)

            fig1 = go.Figure()
            fig1.add_trace(go.Scatter(x=x, y=y_z, mode='lines', name='N(0,1)',
                                      line=dict(color='#4CAF50', width=2, dash='dash')))
            fig1.add_trace(go.Scatter(x=x, y=y_t, mode='lines', name=f't[{nu_val}]',
                                      line=dict(color='#e63946', width=3)))
            fig1.update_layout(
                xaxis_title="x", yaxis_title="f(x)", height=420,
                title=dict(text=f"t[{nu_val}] vs N(0,1) — a mayor grados de libertad, más se parece a la normal",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig1)
            st.plotly_chart(fig1, use_container_width=True)

            diff = np.abs(y_t - y_z)
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric("Diferencia máxima de densidades", f"{diff.max():.4f}")
                st.markdown(
                    f"Con $\\nu = {nu_val}$, la diferencia máxima entre la densidad $t$ y la normal estándar es "
                    f"**{diff.max():.4f}**. Para $\\nu \\geq 30$ esta diferencia es prácticamente despreciable."
                )
            with col_b:
                st.markdown("**Cuantiles comparados:**")
                for a in [0.90, 0.95, 0.975, 0.99]:
                    q_t = stats.t.ppf(a, df=nu_val)
                    q_z = stats.norm.ppf(a)
                    st.markdown(f"- Cuantil {a}: t = {q_t:.3f} | z = {q_z:.3f} (dif. = {abs(q_t-q_z):.3f})")

        with vis2:
            st.markdown("### Densidad de la distribución F[m,n]")
            st.markdown(
                "Explora cómo cambia la forma de la densidad $F$ al variar los grados de libertad. "
                "Recuerda: el soporte es $(0, +\\infty)$ y $E[X] = n/(n-2)$ para $n > 2$."
            )
            col_m, col_n = st.columns(2)
            with col_m:
                m_val = st.slider("Grados de libertad m (numerador)", 1, 30, 5, key="m_F")
            with col_n:
                n_val = st.slider("Grados de libertad n (denominador)", 3, 50, 10, key="n_F")

            x_f = np.linspace(0.01, 6, 600)
            y_f = stats.f.pdf(x_f, dfn=m_val, dfd=n_val)
            mean_F = n_val / (n_val - 2) if n_val > 2 else None
            mean_F_str = f"{mean_F:.3f}" if mean_F is not None else "indefinida"

            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(x=x_f, y=y_f, mode='lines',
                                      name=f'F[{m_val},{n_val}]',
                                      line=dict(color='#2196F3', width=3),
                                      fill='tozeroy', fillcolor='rgba(33,150,243,0.12)'))
            if mean_F is not None:
                fig2.add_vline(x=mean_F, line_dash='dash', line_color='#FF9800',
                               annotation_text=f"E[X]={mean_F:.2f}",
                               annotation_font_color='#FF9800')
            fig2.update_layout(
                xaxis_title="x", yaxis_title="f(x)", height=400,
                title=dict(
                    text=f"F[{m_val},{n_val}]: soporte (0, inf), E[X] = {mean_F_str}",
                    font=dict(color='white', size=13)
                ),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig2)
            st.plotly_chart(fig2, use_container_width=True)

            col_c, col_d = st.columns(2)
            with col_c:
                if mean_F is not None:
                    st.markdown(f"**$E[X] = n/(n-2) = {n_val}/{n_val-2} = {mean_F:.4f}$**")
                else:
                    st.markdown("**$E[X]$ no está definida** para $n \\leq 2$")
            with col_d:
                p95 = stats.f.ppf(0.95, dfn=m_val, dfd=n_val)
                st.markdown(f"**Cuantil 95%:** F_0.95[{m_val},{n_val}] = {p95:.4f}")

        with vis3:
            st.markdown("### Construcción simulada de la t[nu]")
            st.markdown(
                "La Definición 2 dice que $X = Z / \\sqrt{W/\\nu}$ con $Z \\sim \\mathcal{N}(0,1)$ "
                "y $W \\sim \\chi^2[\\nu]$ independientes. "
                "Simulamos realizaciones de esta construcción y comparamos con la densidad teórica."
            )
            col_e, col_f = st.columns(2)
            with col_e:
                nu_sim = st.slider("Grados de libertad", 1, 30, 3, key="nu_sim")
            with col_f:
                n_sim = st.select_slider("Número de simulaciones", options=[500, 1000, 5000, 10000, 50000], value=5000)

            rng = np.random.default_rng(42)
            Z_sim = rng.standard_normal(n_sim)
            W_sim = rng.chisquare(df=nu_sim, size=n_sim)
            X_sim = Z_sim / np.sqrt(W_sim / nu_sim)

            x_teo = np.linspace(-6, 6, 500)
            y_teo = stats.t.pdf(x_teo, df=nu_sim)

            fig3 = go.Figure()
            fig3.add_trace(go.Histogram(
                x=np.clip(X_sim, -6, 6), histnorm='probability density',
                nbinsx=80, name='Simulacion', marker_color='rgba(156,39,176,0.5)',
                marker_line_color='rgba(156,39,176,0.9)', marker_line_width=0.5
            ))
            fig3.add_trace(go.Scatter(
                x=x_teo, y=y_teo, mode='lines', name=f't[{nu_sim}] teorica',
                line=dict(color='#e63946', width=3)
            ))
            fig3.update_layout(
                xaxis_title="x", yaxis_title="Densidad", barmode='overlay', height=420,
                title=dict(text=f"Construccion simulada de t[{nu_sim}] con {n_sim:,} muestras",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig3)
            st.plotly_chart(fig3, use_container_width=True)
            st.caption(
                "El histograma es la distribución empírica de Z / raiz(W/nu). "
                "La curva roja es la densidad teórica t[nu]. "
                "A mayor número de simulaciones, mejor la aproximación."
            )


# ═══════════════════════════════════════════════════════════════════════════
# PESTAÑA 2 — ESQUEMA GENERAL DE ESTIMACIÓN
# ═══════════════════════════════════════════════════════════════════════════
with tabs[1]:
    st.markdown("## Esquema General de Estimación")
    st.markdown(
        "Aquí cambia el enfoque del curso: hasta ahora **conocíamos** todos los parámetros de la distribución. "
        "A partir de este punto, **partimos de la distribución pero desconocemos uno o más parámetros** $\\theta$. "
        "El objetivo es **estimarlos** a partir de datos."
    )

    teoria_e, visual_e = st.tabs(["📖 Teoría", "🎮 Visualización interactiva"])

    with teoria_e:

        section("0 · Motivación — El nuevo problema")

        st.markdown('<div class="obs-box"><span class="label-obs">Problema motivador</span>', unsafe_allow_html=True)
        st.markdown("Antes hacíamos:")
        st.latex(r"Y \sim F_Y(\theta, \ldots) \quad \Rightarrow \quad P(Y \in I_2) = \;?")
        st.markdown("Calculábamos probabilidades porque **conocíamos** $F_Y$ **y** los parámetros $\\theta$.")
        st.markdown("---")
        st.markdown("**Ahora el problema es diferente:**")
        st.latex(r"\text{Partimos de } Y \sim F_Y(\theta) \text{ con } \theta \text{ desconocido}")
        st.markdown("**Objetivo:** estimar $\\theta$ a partir de datos.")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="ejemplo-box"><span class="label-ej">Ejemplo motivador</span>', unsafe_allow_html=True)
        st.markdown(
            "Sea $Y$ = talla de un adulto. Sabemos que $Y \\sim \\mathcal{N}(\\theta, \\sigma = 10)$, "
            "pero $\\theta$ (la media poblacional) **es desconocida**. "
            "También: $Y \\sim U[140, 200]$ — aquí podría desconocerse algún parámetro de la distribución."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 0 — Especificar el modelo</span>', unsafe_allow_html=True)
        st.markdown("Declarar la familia de distribuciones y el parámetro desconocido:")
        st.latex(r"Y \;\sim\; F_Y(\theta), \qquad \theta \text{ desconocido}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 1 — Definir la muestra aleatoria</span>', unsafe_allow_html=True)
        st.markdown(
            "Definir $\\mathbf{X} = (X_1, X_2, \\ldots, X_N)$ donde cada $X_j$ es una variable aleatoria tal que:"
        )
        st.markdown("- **i)** $F_{X_j} = F_Y$ para todo $j = 1, 2, \\ldots, N$")
        st.markdown("- **ii)** $(X_1, X_2, \\ldots, X_N)$ son **independientes**")
        st.markdown(
            "Se dice que $(X_1, \\ldots, X_N)$ es una muestra **i.i.d.** $F_Y(\\theta)$. "
            "$X_j$ representa la observación del $j$-ésimo elemento de la muestra."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 2 — Definir el estimador</span>', unsafe_allow_html=True)
        st.markdown("El **estimador** de $\\theta$ es una función de la muestra:")
        st.latex(r"\hat{\theta} = \hat{\theta}_N = g(X_1, X_2, \ldots, X_N)")
        st.markdown("**Importante:** $\\hat{\\theta}$ es una **variable aleatoria** (depende de la muestra).")
        st.markdown("**Ejemplo canónico:**")
        st.latex(r"\hat{\theta} = \bar{X}_N = \frac{1}{N}\sum_{j=1}^N X_j")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 3 — Distribución muestral (Sampling Distribution)</span>', unsafe_allow_html=True)
        st.markdown("Hallar la distribución de $\\hat{\\theta}$:")
        st.latex(r"F_{\hat{\theta}} = F_{\hat{\theta}}(\theta, N, \ldots)")
        st.markdown(
            "Esta distribución se llama **distribución muestral** (*Sampling Distribution*). "
            "Depende de $\\theta$ (desconocido) y del tamaño de muestra $N$."
        )
        st.markdown("**Ejemplo:** si $Y \\sim \\mathcal{N}(\\theta, \\sigma^2)$ con $\\sigma^2$ conocida:")
        st.latex(r"\hat{\theta} = \bar{X}_N \;\sim\; \mathcal{N}\!\left(\theta,\,\frac{\sigma^2}{N}\right)")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="obs-box"><span class="label-obs">Verificación del ejemplo</span>', unsafe_allow_html=True)
        st.markdown("$\\hat{\\theta} = \\sum_{j=1}^N \\alpha_j X_j$ con $\\alpha_j = 1/N$:")
        st.latex(r"E[\hat{\theta}] = \frac{1}{N}\sum_{j=1}^N E[X_j] = \frac{1}{N}(N\theta) = \theta")
        st.latex(r"\text{Var}(\hat{\theta}) = \frac{\sigma^2}{N}")
        st.latex(r"\Rightarrow\quad \hat{\theta} \;\sim\; \mathcal{N}\!\left(\theta,\;\frac{\sigma^2}{N}\right)")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 4 — Estadístico pivotal</span>', unsafe_allow_html=True)
        st.markdown(
            "Definir el **estadístico** $T$ (variable aleatoria) y hallar su distribución $F_T$, "
            "donde $F_T$ **no depende de** $\\theta$."
        )
        st.latex(r"T = T(\hat{\theta},\,\ldots) \;\sim\; F_T \quad (\text{no depende de }\theta)")
        st.markdown("**Ejemplo:** sabemos que $\\hat{\\theta} \\sim \\mathcal{N}(\\theta, \\sigma^2/N)$. Entonces:")
        st.latex(r"T = \frac{\hat{\theta} - \theta}{\sigma/\sqrt{N}} \;\sim\; \mathcal{N}(0,1) = F_T")
        st.markdown(
            "La distribución $F_T = \\mathcal{N}(0,1)$ **no depende de $\\theta$**. "
            "Por eso $T$ se llama **estadístico pivotal**."
        )
        st.markdown("---")
        st.markdown("*Footnote del profesor:* también se puede elegir:")
        st.latex(r"T = \left(\frac{\hat{\theta}-\theta}{\sigma/\sqrt{N}}\right)^2 \;\sim\; \chi^2[1] = F_T")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 5 — Intervalo de confianza</span>', unsafe_allow_html=True)
        st.markdown(
            "**Definición:** Sean $T_i(X_1,\\ldots,X_N)$ y $T_s(X_1,\\ldots,X_N)$ dos variables aleatorias. "
            "El intervalo aleatorio $[T_i,\\, T_s]$ corresponde al **nivel de confianza $(1-\\alpha)$** si:"
        )
        st.latex(r"\mathbb{P}\!\left(T_i(X_1,\ldots,X_N) \;\leq\; \theta \;\leq\; T_s(X_1,\ldots,X_N)\right) = 1-\alpha")
        st.markdown("---")
        st.markdown("**Construcción del intervalo** usando el estadístico $T \\sim \\mathcal{N}(0,1)$:")
        st.markdown("Definimos $z_1 = z_{\\alpha/2}$ y $z_2 = z_{1-\\alpha/2}$ tales que:")
        st.latex(r"\Phi_Z(z_1) = \frac{\alpha}{2}, \qquad \Phi_Z(z_2) = 1 - \frac{\alpha}{2}")
        st.markdown("Por simetría de la normal: $z_2 = -z_1$. Entonces:")
        st.latex(r"\mathbb{P}(z_1 \leq T \leq z_2) = 1-\alpha")
        st.latex(r"\mathbb{P}\!\left(z_1 \leq \frac{\hat{\theta}_N - \theta}{\sigma/\sqrt{N}} \leq z_2\right) = 1-\alpha")
        st.markdown("Despejando $\\theta$:")
        st.latex(r"\mathbb{P}\!\left(\hat{\theta}_N - z_2\cdot\frac{\sigma}{\sqrt{N}} \;\leq\; \theta \;\leq\; \hat{\theta}_N - z_1\cdot\frac{\sigma}{\sqrt{N}}\right) = 1-\alpha")
        st.markdown("Identificamos: $T_i = \\hat{\\theta}_N - z_2 \\cdot \\sigma/\\sqrt{N}$ y $T_s = \\hat{\\theta}_N - z_1 \\cdot \\sigma/\\sqrt{N}$.")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 6 — Margen de error</span>', unsafe_allow_html=True)
        st.markdown('<div class="def-box"><span class="label-def">Definición (Error)</span>', unsafe_allow_html=True)
        st.markdown("El **error** del estimador es la variable aleatoria:")
        st.latex(r"\text{error} = \left|\hat{\theta} - \theta\right| = \left|\hat{\theta}(X_1,\ldots,X_N) - \theta\right|")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="def-box"><span class="label-def">Definición (Margen de error)</span>', unsafe_allow_html=True)
        st.markdown(
            "El **margen de error** para el nivel de confianza $(1-\\alpha)$ es el número $\\varepsilon > 0$ tal que:"
        )
        st.latex(r"\mathbb{P}\!\left(\left|\hat{\theta} - \theta\right| \leq \varepsilon\right) = 1-\alpha")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("**Cálculo del margen de error** (caso normal):")
        st.markdown("Usando el estadístico $T = (\\hat{\\theta}-\\theta)/(\\sigma/\\sqrt{N}) \\sim \\mathcal{N}(0,1)$ y la simetría ($z_2 = -z_1$):")
        st.latex(r"\mathbb{P}\!\left(|\hat{\theta}-\theta| \leq z_2\cdot\frac{\sigma}{\sqrt{N}}\right) = 1-\alpha")
        st.markdown("**Resultado:**")
        st.latex(r"\varepsilon = z_2 \cdot \frac{\sigma}{\sqrt{N}}")
        st.markdown("</div>", unsafe_allow_html=True)

    with visual_e:
        st.markdown("## Visualizaciones interactivas")

        vis_e1, vis_e2 = st.tabs([
            "Intervalo de confianza",
            "Margen de error vs N",
        ])

        with vis_e1:
            st.markdown("### Construcción del intervalo de confianza")
            st.markdown(
                "Fijamos $\\sigma$ y $N$ y variamos el nivel de confianza $(1-\\alpha)$. "
                "La región sombreada es la probabilidad capturada por el intervalo."
            )
            col_p, col_q = st.columns(2)
            with col_p:
                conf = st.slider("Nivel de confianza (1-alfa)", 0.80, 0.99, 0.95, 0.01)
            with col_q:
                sigma_ic = st.slider("Sigma poblacional", 1.0, 20.0, 10.0, 0.5)
                N_ic = st.slider("Tamaño de muestra N", 5, 200, 30, 5)

            alpha_ic = 1 - conf
            z2_ic = stats.norm.ppf(1 - alpha_ic/2)
            margen = z2_ic * sigma_ic / np.sqrt(N_ic)

            x_ic = np.linspace(-4, 4, 600)
            y_ic = stats.norm.pdf(x_ic)
            mask = (x_ic >= -z2_ic) & (x_ic <= z2_ic)

            fig_ic = go.Figure()
            fig_ic.add_trace(go.Scatter(
                x=np.concatenate([[-z2_ic], x_ic[mask], [z2_ic]]),
                y=np.concatenate([[0], y_ic[mask], [0]]),
                fill='toself', fillcolor='rgba(33,150,243,0.25)',
                line=dict(color='rgba(0,0,0,0)'), name=f'Area = {conf:.2f}'
            ))
            fig_ic.add_trace(go.Scatter(x=x_ic, y=y_ic, mode='lines',
                                        name='N(0,1)',
                                        line=dict(color='white', width=2)))
            fig_ic.add_vline(x=-z2_ic, line_dash='dash', line_color='#e63946',
                             annotation_text=f"z1={-z2_ic:.3f}", annotation_font_color='#e63946')
            fig_ic.add_vline(x=z2_ic, line_dash='dash', line_color='#e63946',
                             annotation_text=f"z2={z2_ic:.3f}", annotation_font_color='#e63946')
            fig_ic.update_layout(
                xaxis_title="t", yaxis_title="f(t)", height=380,
                title=dict(text=f"Region de confianza {conf*100:.0f}%: z1={-z2_ic:.3f}, z2={z2_ic:.3f}",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_ic)
            st.plotly_chart(fig_ic, use_container_width=True)

            col_r, col_s = st.columns(2)
            with col_r:
                st.markdown(f"**$z_2 = z_{{1-\\alpha/2}} = {z2_ic:.4f}$**")
                st.markdown(f"**Intervalo:** $[\\hat{{\\theta}} - {margen:.3f},\\; \\hat{{\\theta}} + {margen:.3f}]$")
            with col_s:
                st.markdown(f"**Margen de error:** $\\varepsilon = {z2_ic:.3f} \\times {sigma_ic} / \\sqrt{{{N_ic}}} = {margen:.3f}$")

        with vis_e2:
            st.markdown("### Margen de error en función del tamaño de muestra")
            st.markdown(
                "El margen de error es $\\varepsilon = z_2 \\cdot \\sigma/\\sqrt{N}$. "
                "Observa cómo disminuye conforme aumenta $N$."
            )
            sigma_me = st.slider("Sigma poblacional", 1.0, 20.0, 10.0, 0.5, key="sigma_me")
            N_range = np.arange(5, 501, 5)
            confs_list = [0.90, 0.95, 0.99]
            colors_list = ['#4CAF50', '#2196F3', '#e63946']

            fig_me = go.Figure()
            for c, col in zip(confs_list, colors_list):
                z2 = stats.norm.ppf(1 - (1-c)/2)
                eps = z2 * sigma_me / np.sqrt(N_range)
                fig_me.add_trace(go.Scatter(
                    x=N_range, y=eps, mode='lines', name=f'Conf. {int(c*100)}%',
                    line=dict(color=col, width=2.5)
                ))
            fig_me.update_layout(
                xaxis_title="Tamano de muestra N",
                yaxis_title="Margen de error (epsilon)", height=380,
                title=dict(text=f"Margen de error vs N (sigma={sigma_me})", font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_me)
            st.plotly_chart(fig_me, use_container_width=True)
            st.markdown(
                "> **Conclusión clave:** para reducir el margen de error a la mitad, "
                "necesitas **cuadruplicar** el tamaño de muestra, dado que $\\varepsilon \\propto 1/\\sqrt{N}$."
            )


# ═══════════════════════════════════════════════════════════════════════════
# PESTAÑA 3 — DISTRIBUCIONES MUESTRALES
# ═══════════════════════════════════════════════════════════════════════════
with tabs[2]:
    st.markdown("## Distribuciones Muestrales de Poblaciones Normales")
    st.markdown(
        "Aplicamos el Esquema General de Estimación a cuatro escenarios concretos "
        "de poblaciones normales. El objetivo en cada caso es encontrar el estadístico pivotal $T$."
    )

    teoria_dm, visual_dm = st.tabs(["📖 Teoría", "🎮 Visualización interactiva"])

    with teoria_dm:

        section("Resumen de los cuatro escenarios")
        st.markdown(
            "| Caso | Población | Parámetro $\\theta$ | Lo que se conoce | Estadístico $T$ |\n"
            "|------|-----------|---------------------|------------------|------------------|\n"
            "| I | $\\mathcal{N}(\\theta, \\sigma^2)$ | $\\mu$ (media) | $\\sigma^2$ conocida | $Z \\sim \\mathcal{N}(0,1)$ |\n"
            "| II | $\\mathcal{N}(\\mu, \\theta)$ | $\\sigma^2$ (varianza) | $\\mu$ desconocida | $\\chi^2[N-1]$ |\n"
            "| III | $\\mathcal{N}(\\theta, \\sigma^2)$ | $\\mu$ (media) | $\\sigma^2$ desconocida | $t[N-1]$ |\n"
            "| IV | Dos poblaciones normales | $\\sigma_2^2/\\sigma_1^2$ | todo desconocido | $F[N_2-1, N_1-1]$ |\n"
        )

        st.markdown("---")

        section("Caso I — Estimar la media mu con varianza sigma² conocida")

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 0</span>', unsafe_allow_html=True)
        st.latex(r"Y \;\sim\; \mathcal{N}(\theta,\;\sigma^2), \quad \theta = \mu \text{ desconocido},\quad \sigma^2 \text{ conocido}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Pasos 1 y 2 — Muestra y estimador</span>', unsafe_allow_html=True)
        st.latex(r"(X_1,\ldots,X_N)\text{ i.i.d. }\mathcal{N}(\theta,\sigma^2), \qquad \hat{\theta} = \bar{X}_N = \frac{1}{N}\sum_{j=1}^N X_j")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 3 — Distribución muestral</span>', unsafe_allow_html=True)
        st.latex(r"\hat{\theta} = \bar{X}_N \;\sim\; \mathcal{N}\!\left(\theta,\;\frac{\sigma^2}{N}\right)")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 4 — Estadístico pivotal</span>', unsafe_allow_html=True)
        st.latex(r"Z = \frac{\hat{\theta} - \theta}{\sigma/\sqrt{N}} \;\sim\; \mathcal{N}(0,1) = F_T")
        st.markdown("$F_T = \\mathcal{N}(0,1)$ no depende de $\\theta$. ✓")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")

        section("Caso II — Estimar la varianza sigma² con mu desconocida")

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 0</span>', unsafe_allow_html=True)
        st.latex(r"Y \;\sim\; \mathcal{N}(\mu,\;\theta), \quad \theta = \sigma^2 \text{ desconocido},\quad \mu \text{ desconocida}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Pasos 1 y 2 — Muestra y estimador</span>', unsafe_allow_html=True)
        st.markdown("El estimador natural de $\\sigma^2$ es la **varianza muestral** (con divisor $N-1$):")
        st.latex(r"\hat{\theta} = S^2 = \frac{1}{N-1}\sum_{j=1}^N (X_j - \bar{X}_N)^2")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 3 — Distribución muestral</span>', unsafe_allow_html=True)
        st.markdown('<div class="teo-box"><span class="label-teo">Teorema</span>', unsafe_allow_html=True)
        st.latex(r"\hat{\theta}_N = S^2 \;\sim\; G\!\left(\frac{N-1}{2},\;\frac{2}{N-1}\theta\right)")
        st.markdown("De donde:")
        st.latex(r"E[\hat{\theta}_N] = \theta \quad (\text{insesgado}), \qquad \text{Var}(\hat{\theta}_N) = \frac{2\sigma^4}{N-1}")
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="obs-box"><span class="label-obs">¿Por qué el divisor es N-1 y no N?</span>', unsafe_allow_html=True)
        st.markdown("El estimador con divisor $N$ es $\\tilde{\\theta} = \\frac{1}{N}\\sum(X_j - \\bar{X})^2$.")
        st.markdown("Se puede demostrar que:")
        st.latex(r"E\!\left[\frac{1}{N}\sum_{j=1}^N(X_j-\bar{X})^2\right] = \frac{N-1}{N}\,\sigma^2 \;\neq\; \sigma^2")
        st.markdown(
            "Es decir, $\\tilde{\\theta}$ es **sesgado**. Por eso se usa $S^2$ con divisor $N-1$, que es insesgado. "
            "Como $\\tilde{\\theta} = \\frac{N-1}{N} S^2$:"
        )
        st.latex(r"E[\tilde{\theta}] = \frac{N-1}{N}\,E[S^2] = \frac{N-1}{N}\,\sigma^2")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 4 — Estadístico pivotal</span>', unsafe_allow_html=True)
        st.markdown(
            "Buscamos $T = c \\cdot \\hat{\\theta}$ tal que $c\\beta$ (el parámetro de escala) **no dependa de** $\\theta$. "
            "Como $\\hat{\\theta} \\sim G(\\alpha, \\beta)$ con $\\alpha = \\frac{N-1}{2}$ y $\\beta = \\frac{2}{N-1}\\theta$, "
            "necesitamos $c = \\frac{N-1}{\\sigma^2}$. Entonces:"
        )
        st.latex(r"T = \frac{(N-1)\,S^2}{\sigma^2} \;\sim\; G\!\left(\frac{N-1}{2},\;2\right) = \chi^2[N-1] = F_T")
        st.markdown("$F_T = \\chi^2[N-1]$ no depende de $\\theta = \\sigma^2$. ✓")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")

        section("Caso III — Estimar la media mu con varianza sigma² desconocida")

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 0</span>', unsafe_allow_html=True)
        st.latex(r"Y \;\sim\; \mathcal{N}(\theta,\;\sigma^2), \quad \theta = \mu \text{ desconocido},\quad \sigma^2 \text{ también desconocida}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Pasos 1 y 3</span>', unsafe_allow_html=True)
        st.latex(r"(X_1,\ldots,X_N)\text{ i.i.d. }\mathcal{N}(\theta,\sigma^2), \qquad \hat{\theta} = \bar{X}_N \;\sim\; \mathcal{N}\!\left(\theta,\;\frac{\sigma^2}{N}\right)")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 4 — Estadístico pivotal</span>', unsafe_allow_html=True)
        st.markdown(
            "En el Caso I usaríamos $Z = (\\hat{\\theta}-\\theta)/(\\sigma/\\sqrt{N})$, "
            "pero ahora $\\sigma$ es **desconocida**. La solución: sustituir $\\sigma$ por $S$."
        )
        st.markdown("Definimos:")
        st.latex(r"Z = \frac{\hat{\theta}_N - \theta}{\sigma/\sqrt{N}} \;\sim\; \mathcal{N}(0,1)")
        st.latex(r"W = \frac{(N-1)\,S^2}{\sigma^2} \;\sim\; \chi^2[N-1]")
        st.markdown("Además: $Z$ y $W$ son **independientes** (resultado válido para poblaciones normales). Por la Definición 2 de la $t$-Student:")
        st.latex(r"T = \frac{Z}{\sqrt{W/(N-1)}} = \frac{\hat{\theta}_N - \theta}{S/\sqrt{N}} \;\sim\; t[N-1] = F_T")
        st.markdown("$F_T = t[N-1]$ no depende de $\\theta$ ni de $\\sigma^2$. ✓")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="obs-box"><span class="label-obs">Interpretación de los grados de libertad</span>', unsafe_allow_html=True)
        st.markdown(
            "Los $N-1$ grados de libertad reflejan que al estimar $\\bar{X}$ a partir de los mismos datos, "
            "se pierde 1 grado de libertad. Con $N$ datos, la varianza muestral "
            "tiene solo $N-1$ desvíos independientes."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")

        section("Caso IV — Dos poblaciones: estimar theta = sigma₂²/sigma₁²")

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 0</span>', unsafe_allow_html=True)
        st.markdown("Dos poblaciones normales, todos los parámetros desconocidos:")
        st.latex(r"Y_1 \;\sim\; \mathcal{N}(\mu_1,\;\sigma_1^2), \qquad Y_2 \;\sim\; \mathcal{N}(\mu_2,\;\sigma_2^2), \qquad \theta = \frac{\sigma_2^2}{\sigma_1^2}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Pasos 1 y 2 — Dos muestras y estimador</span>', unsafe_allow_html=True)
        st.markdown("**Población 1:** $(X_1^{(1)}, \\ldots, X_{N_1}^{(1)})$ i.i.d. $\\mathcal{N}(\\mu_1, \\sigma_1^2)$")
        st.markdown("**Población 2:** $(X_1^{(2)}, \\ldots, X_{N_2}^{(2)})$ i.i.d. $\\mathcal{N}(\\mu_2, \\sigma_2^2)$")
        st.markdown("Los vectores son **independientes entre sí**. El estimador natural:")
        st.latex(r"\hat{\theta} = \frac{S_2^2}{S_1^2}, \qquad S_k^2 = \frac{1}{N_k-1}\sum_{j=1}^{N_k}(X_j^{(k)} - \bar{X}^{(k)})^2")
        st.markdown("Nótese que $S_1^2$ y $S_2^2$ son **independientes** (provienen de muestras disjuntas).")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 4 — Estadístico pivotal</span>', unsafe_allow_html=True)
        st.markdown("Del Caso II aplicado a cada población:")
        st.latex(r"W_2 = \frac{(N_2-1)\,S_2^2}{\sigma_2^2} \;\sim\; \chi^2[N_2-1], \qquad W_1 = \frac{(N_1-1)\,S_1^2}{\sigma_1^2} \;\sim\; \chi^2[N_1-1]")
        st.markdown("$W_1$ y $W_2$ son **independientes**. Por la definición de la distribución $F$:")
        st.latex(r"T = \frac{W_2/(N_2-1)}{W_1/(N_1-1)} \;\sim\; F[N_2-1,\;N_1-1] = F_T")
        st.markdown("Desarrollando:")
        st.latex(r"T = \frac{S_2^2/\sigma_2^2}{S_1^2/\sigma_1^2} = \frac{\hat{\theta}}{\theta}")
        st.markdown("$F_T = F[N_2-1, N_1-1]$ no depende de $\\theta$. ✓")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="obs-box"><span class="label-obs">Observación adicional — S* vs S²</span>', unsafe_allow_html=True)
        st.markdown(
            "Si $\\mu$ es **conocida**, se define $S_*^2 = \\frac{1}{N}\\sum_{j=1}^N(X_j - \\mu)^2$. En este caso:"
        )
        st.latex(r"\frac{N\,S_*^2}{\sigma^2} \;\sim\; \chi^2[N]")
        st.markdown(
            "Comparar con el caso donde $\\mu$ es desconocida: $\\frac{(N-1)S^2}{\\sigma^2} \\sim \\chi^2[N-1]$. "
            "El hecho de **estimar** $\\mu$ a partir de los mismos datos cuesta exactamente **1 grado de libertad**."
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with visual_dm:
        st.markdown("## Visualizaciones interactivas")

        vis_dm1, vis_dm2, vis_dm3 = st.tabs([
            "Distribucion de S²",
            "Caso III: t vs Z",
            "Caso IV: cociente F",
        ])

        with vis_dm1:
            st.markdown("### Caso II — Distribución de (N-1)S²/sigma²")
            st.markdown(
                "El estadístico $(N-1)S^2/\\sigma^2 \\sim \\chi^2[N-1]$. "
                "Simulamos muestras de una normal y verificamos que el estadístico sigue esa distribución."
            )
            col_dm1a, col_dm1b = st.columns(2)
            with col_dm1a:
                N_dm1 = st.slider("Tamano de muestra N", 5, 100, 20, key="N_dm1")
                sigma_dm1 = st.slider("Sigma real", 1.0, 10.0, 3.0, 0.5, key="sig_dm1")
                n_rep = st.select_slider("Replicas", [500, 2000, 10000], 2000, key="rep_dm1")

            rng2 = np.random.default_rng(123)
            muestras = rng2.normal(0, sigma_dm1, (n_rep, N_dm1))
            S2_vals = np.var(muestras, axis=1, ddof=1)
            stat_vals = (N_dm1 - 1) * S2_vals / sigma_dm1**2

            x_chi = np.linspace(0.01, 3*(N_dm1-1), 500)
            y_chi = stats.chi2.pdf(x_chi, df=N_dm1-1)

            fig_dm1 = go.Figure()
            fig_dm1.add_trace(go.Histogram(
                x=stat_vals, histnorm='probability density', nbinsx=60,
                name='(N-1)S2/sigma2 simulado',
                marker_color='rgba(33,150,243,0.5)', marker_line_color='rgba(33,150,243,0.9)',
                marker_line_width=0.5
            ))
            fig_dm1.add_trace(go.Scatter(
                x=x_chi, y=y_chi, mode='lines',
                name=f'chi2[{N_dm1-1}] teorica',
                line=dict(color='#e63946', width=3)
            ))
            fig_dm1.update_layout(
                xaxis_title="(N-1)S2/sigma2", yaxis_title="Densidad", height=400,
                title=dict(text=f"(N-1)S2/sigma2 ~ chi2[{N_dm1-1}]  (N={N_dm1}, sigma={sigma_dm1})",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_dm1)
            fig_dm1.update_xaxes(range=[0, min(4*(N_dm1-1), x_chi[-1])])
            st.plotly_chart(fig_dm1, use_container_width=True)

            with col_dm1b:
                st.markdown(f"**Media empírica del estadístico:** {stat_vals.mean():.2f}")
                st.markdown(f"**Media teórica** (chi2[{N_dm1-1}]): {N_dm1-1}")
                st.markdown(f"**Varianza empírica:** {stat_vals.var():.2f}")
                st.markdown(f"**Varianza teórica** (2(N-1)): {2*(N_dm1-1)}")

        with vis_dm2:
            st.markdown("### Caso III — ¿Por qué t[N-1] y no N(0,1)?")
            st.markdown(
                "Cuando $\\sigma$ es desconocida y la reemplazamos por $S$, el estadístico "
                "$T = (\\bar{X}-\\theta)/(S/\\sqrt{N})$ ya no sigue una normal estándar: sigue una $t[N-1]$."
            )
            N_dm2 = st.slider("Tamano de muestra N", 3, 50, 10, key="N_dm2")
            sigma_dm2 = 4.0
            n_rep2 = 10000

            rng3 = np.random.default_rng(99)
            muestras2 = rng3.normal(0, sigma_dm2, (n_rep2, N_dm2))
            medias = muestras2.mean(axis=1)
            S_vals = muestras2.std(axis=1, ddof=1)
            T_vals = medias / (S_vals / np.sqrt(N_dm2))

            x_cmp = np.linspace(-6, 6, 500)
            y_t_cmp = stats.t.pdf(x_cmp, df=N_dm2-1)
            y_z_cmp = stats.norm.pdf(x_cmp)

            fig_dm2 = go.Figure()
            fig_dm2.add_trace(go.Histogram(
                x=np.clip(T_vals, -6, 6), histnorm='probability density', nbinsx=80,
                name='T = (Xbar-theta)/(S/raiz(N))', opacity=0.6,
                marker_color='rgba(156,39,176,0.5)'
            ))
            fig_dm2.add_trace(go.Scatter(x=x_cmp, y=y_t_cmp, mode='lines',
                                         name=f't[{N_dm2-1}] teorica',
                                         line=dict(color='#e63946', width=3)))
            fig_dm2.add_trace(go.Scatter(x=x_cmp, y=y_z_cmp, mode='lines',
                                         name='N(0,1)',
                                         line=dict(color='#4CAF50', width=2, dash='dash')))
            fig_dm2.update_layout(
                xaxis_title="Valor del estadistico", yaxis_title="Densidad", height=420,
                title=dict(text=f"Estadistico T ~ t[{N_dm2-1}]  (N={N_dm2})",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_dm2)
            st.plotly_chart(fig_dm2, use_container_width=True)
            st.caption(
                "El histograma es la distribucion empirica de T = (Xbar-theta)/(S/raiz(N)). "
                "Para N pequeno las colas son mas anchas que la normal. "
                "A medida que N crece, la t converge a la normal."
            )

        with vis_dm3:
            st.markdown("### Caso IV — Distribución del cociente S₂²/S₁²")
            st.markdown(
                "Cuando $\\sigma_1^2 = \\sigma_2^2$ (es decir, $\\theta = 1$), "
                "el estadístico $T = S_2^2/S_1^2 \\sim F[N_2-1, N_1-1]$."
            )
            col_dm3a, col_dm3b = st.columns(2)
            with col_dm3a:
                N1_dm3 = st.slider("N1 (muestra 1)", 5, 60, 20, key="N1_dm3")
            with col_dm3b:
                N2_dm3 = st.slider("N2 (muestra 2)", 5, 60, 15, key="N2_dm3")
            sigma_both = 5.0

            n_rep3 = 10000
            rng4 = np.random.default_rng(77)
            m1 = rng4.normal(0, sigma_both, (n_rep3, N1_dm3))
            m2 = rng4.normal(0, sigma_both, (n_rep3, N2_dm3))
            S1_sq = np.var(m1, axis=1, ddof=1)
            S2_sq = np.var(m2, axis=1, ddof=1)
            F_vals = S2_sq / S1_sq

            x_f_dm3 = np.linspace(0.01, 8, 500)
            y_f_dm3 = stats.f.pdf(x_f_dm3, dfn=N2_dm3-1, dfd=N1_dm3-1)

            fig_dm3 = go.Figure()
            fig_dm3.add_trace(go.Histogram(
                x=np.clip(F_vals, 0, 8), histnorm='probability density', nbinsx=80,
                name='S2²/S1² simulado', opacity=0.6,
                marker_color='rgba(255,152,0,0.5)'
            ))
            fig_dm3.add_trace(go.Scatter(
                x=x_f_dm3, y=y_f_dm3, mode='lines',
                name=f'F[{N2_dm3-1},{N1_dm3-1}] teorica',
                line=dict(color='#2196F3', width=3)
            ))
            fig_dm3.update_layout(
                xaxis_title="S2²/S1²", yaxis_title="Densidad", height=400,
                title=dict(text=f"S2²/S1² ~ F[{N2_dm3-1},{N1_dm3-1}]  (N1={N1_dm3}, N2={N2_dm3})",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_dm3)
            fig_dm3.update_xaxes(range=[0, 8])
            st.plotly_chart(fig_dm3, use_container_width=True)
            st.caption(
                f"Simulacion con sigma1=sigma2={sigma_both} (theta=1). "
                "El estadistico T = S2²/S1² sigue una F[N2-1, N1-1]."
            )


# ═══════════════════════════════════════════════════════════════════════════
# PESTAÑA 4 — PROPIEDADES DE ESTIMADORES
# ═══════════════════════════════════════════════════════════════════════════
with tabs[3]:
    st.markdown("## Propiedades de Estimadores")
    st.markdown(
        "Una vez que tenemos un estimador $\\hat{\\theta}$, necesitamos evaluarlo. "
        "¿Es bueno? ¿Hay uno mejor? "
        "El profesor presenta los criterios formales. **La población no necesita ser normal.**"
    )

    teoria_pe, visual_pe = st.tabs(["📖 Teoría", "🎮 Visualización interactiva"])

    with teoria_pe:

        section("0 · Marco general")

        st.markdown('<div class="obs-box"><span class="label-obs">Contexto</span>', unsafe_allow_html=True)
        st.markdown(
            "La población **no es necesariamente normal**. Solo necesitamos que $\\hat{\\theta} = \\hat{\\theta}(X_1, \\ldots, X_N)$ "
            "sea una variable aleatoria. Como tal, tiene sentido hablar de:"
        )
        st.markdown("- Su función de distribución $F_{\\hat{\\theta}}$")
        st.markdown("- Probabilidades: $P(\\hat{\\theta} < 1/3)$")
        st.markdown("- Esperanza: $E[g(\\hat{\\theta})]$, etc.")
        st.markdown("</div>", unsafe_allow_html=True)

        section("1 · Definiciones fundamentales")

        st.markdown('<div class="def-box"><span class="label-def">Definición 1 — Insesgado (centrado)</span>', unsafe_allow_html=True)
        st.markdown("$\\hat{\\theta}$ es **insesgado** (o centrado) si:")
        st.latex(r"E[\hat{\theta}] = \theta")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="def-box"><span class="label-def">Definición 2 — Sesgo</span>', unsafe_allow_html=True)
        st.markdown("El **sesgo** del estimador $\\hat{\\theta}$ es:")
        st.latex(r"B(\hat{\theta}) = E[\hat{\theta}] - \theta")
        st.markdown("Nótese: $\\hat{\\theta}$ es insesgado $\\Leftrightarrow$ $B(\\hat{\\theta}) = 0$.")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="def-box"><span class="label-def">Definición 3 — Error Cuadrático Medio (ECM / MSE)</span>', unsafe_allow_html=True)
        st.markdown("El **ECM** del estimador $\\hat{\\theta}$ es:")
        st.latex(r"\text{ECM}(\hat{\theta}) = E\!\left[(\hat{\theta} - \theta)^2\right]")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="def-box"><span class="label-def">Definición 4 — Eficiencia relativa</span>', unsafe_allow_html=True)
        st.markdown(
            "Sean $\\hat{\\theta}$ y $\\tilde{\\theta}$ dos estimadores insesgados de $\\theta$. "
            "Se dice que $\\hat{\\theta}$ es **más eficiente** que $\\tilde{\\theta}$ si:"
        )
        st.latex(r"\text{Var}(\hat{\theta}) < \text{Var}(\tilde{\theta})")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="def-box"><span class="label-def">Definición 5 — Estimador Insesgado Óptimo (EIO)</span>', unsafe_allow_html=True)
        st.markdown(
            "$\\hat{\\theta}$ es **Estimador Insesgado Óptimo (EIO)** si $E[\\hat{\\theta}] = \\theta$ y:"
        )
        st.latex(r"\text{Var}(\hat{\theta}) \;\leq\; \text{Var}(\tilde{\theta}), \quad \forall\;\tilde{\theta}\text{ insesgado}")
        st.markdown("</div>", unsafe_allow_html=True)

        section("2 · Teorema fundamental — Descomposición del ECM")

        st.markdown('<div class="teo-box"><span class="label-teo">Teorema 2</span>', unsafe_allow_html=True)
        st.latex(r"\text{ECM}(\hat{\theta}) = \text{Var}(\hat{\theta}) + \left(B(\hat{\theta})\right)^2")
        st.markdown("</div>", unsafe_allow_html=True)

        with st.expander("Ver demostración"):
            st.latex(r"\text{ECM}(\hat{\theta}) = E\!\left[(\hat{\theta}-\theta)^2\right]")
            st.markdown("Sumamos y restamos $E[\\hat{\\theta}]$ dentro del cuadrado:")
            st.latex(r"= E\!\left[\bigl((\hat{\theta} - E[\hat{\theta}]) + (E[\hat{\theta}]-\theta)\bigr)^2\right]")
            st.latex(r"= E\!\left[(\hat{\theta}-E[\hat{\theta}])^2\right] + 2\,E\!\left[(\hat{\theta}-E[\hat{\theta}])(E[\hat{\theta}]-\theta)\right] + (E[\hat{\theta}]-\theta)^2")
            st.markdown(
                "El término cruzado vale cero porque $E[\\hat{\\theta}] - \\theta$ es constante y "
                "$E[\\hat{\\theta} - E[\\hat{\\theta}]] = 0$. Luego:"
            )
            st.latex(r"= \text{Var}(\hat{\theta}) + 0 + (B(\hat{\theta}))^2 \qquad\blacksquare")

        st.markdown('<div class="cor-box"><span class="label-cor">Corolario</span>', unsafe_allow_html=True)
        st.latex(r"B(\hat{\theta}) = 0 \;\Longleftrightarrow\; \text{ECM}(\hat{\theta}) = \text{Var}(\hat{\theta})")
        st.markdown("Para estimadores insesgados, ECM y varianza coinciden.")
        st.markdown("</div>", unsafe_allow_html=True)

        section("3 · Ejemplos del profesor")

        st.markdown('<div class="ejemplo-box"><span class="label-ej">Ejemplo 1 — Dos medias muestrales de distinto tamaño</span>', unsafe_allow_html=True)
        st.markdown("Sea $Y \\sim F_Y(\\theta)$ con $\\theta = EY$. Dos estimadores:")
        st.latex(r"\hat{\theta} = \frac{1}{N}\sum_{j=1}^N X_j, \qquad \tilde{\theta} = \frac{1}{M}\sum_{j=1}^M X_j, \quad M < N")
        with st.expander("Ver análisis completo"):
            st.markdown("**1) Sesgo:**")
            st.latex(r"E[\hat{\theta}] = \theta \;\Rightarrow\; B(\hat{\theta})=0, \qquad E[\tilde{\theta}] = \theta \;\Rightarrow\; B(\tilde{\theta})=0")
            st.markdown("Ambos son **insesgados**.")
            st.markdown("**2) ECM = Varianza (sesgo = 0):**")
            st.latex(r"\text{Var}(\hat{\theta}) = \frac{\sigma_Y^2}{N}, \qquad \text{Var}(\tilde{\theta}) = \frac{\sigma_Y^2}{M}")
            st.markdown("**3) Comparación:**")
            st.latex(r"\text{Var}(\hat{\theta}) < \text{Var}(\tilde{\theta}) \;\Leftrightarrow\; M < N")
            st.markdown("**Conclusión:** $\\hat{\\theta}$ (tamaño $N$) es **más eficiente** que $\\tilde{\\theta}$ (tamaño $M < N$).")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="ejemplo-box"><span class="label-ej">Ejemplo 2 — S² (insesgado) vs S̃² (sesgado). Y ~ N(mu, theta), theta = sigma²</span>', unsafe_allow_html=True)
        st.markdown("Comparamos:")
        st.latex(r"\hat{\theta} = S^2 = \frac{1}{N-1}\sum(X_j-\bar{X})^2 \qquad \text{vs} \qquad \tilde{\theta} = \frac{N-1}{N}\,S^2 = \frac{1}{N}\sum(X_j-\bar{X})^2")
        with st.expander("Ver análisis completo"):
            st.markdown("**Sabemos** que $\\hat{\\theta} = S^2 \\sim G\\!\\left(\\frac{N-1}{2}, \\frac{2}{N-1}\\theta\\right)$, luego:")
            st.latex(r"E[\hat{\theta}] = \theta, \qquad \text{Var}(\hat{\theta}) = \frac{2\theta^2}{N-1}")
            st.markdown("Como $\\tilde{\\theta} = \\frac{N-1}{N}\\hat{\\theta}$:")
            st.latex(r"E[\tilde{\theta}] = \frac{N-1}{N}\,\theta, \qquad B(\tilde{\theta}) = -\frac{\theta}{N}")
            st.markdown("$\\tilde{\\theta}$ es **sesgado** (subestima $\\sigma^2$). Sin embargo:")
            st.latex(r"\text{Var}(\tilde{\theta}) = \left(\frac{N-1}{N}\right)^2\frac{2\theta^2}{N-1} < \text{Var}(\hat{\theta})")
            st.markdown(
                "Se puede verificar que $\\text{ECM}(\\tilde{\\theta}) < \\text{ECM}(\\hat{\\theta})$. "
                "**Paradoja:** el estimador sesgado $\\tilde{\\theta}$ tiene menor ECM que el insesgado $\\hat{\\theta}$."
            )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="ejemplo-box"><span class="label-ej">Ejemplo 3 — Y ~ U[0, theta] (planteado por el profesor)</span>', unsafe_allow_html=True)
        st.markdown(
            "Sea $Y \\sim U[0, \\theta]$ donde $\\theta$ es el extremo superior desconocido. "
            "Con muestra i.i.d. $(X_1, \\ldots, X_N)$, un estimador natural es el **máximo muestral**: "
            "$\\hat{\\theta} = X_{(N)} = \\max(X_1, \\ldots, X_N)$."
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with visual_pe:
        st.markdown("## Visualizaciones interactivas")

        vis_pe1, vis_pe2, vis_pe3 = st.tabs([
            "Sesgo: S² vs S̃²",
            "Eficiencia vs N",
            "ECM = Var + Sesgo²",
        ])

        with vis_pe1:
            st.markdown("### Visualización del sesgo de un estimador")
            st.markdown(
                "Comparamos la distribución de $S^2$ (insesgado) y $\\tilde{S}^2 = \\frac{N-1}{N}S^2$ "
                "(sesgado) respecto al valor real $\\theta = \\sigma^2$."
            )
            col_pe1a, col_pe1b = st.columns(2)
            with col_pe1a:
                N_pe1 = st.slider("Tamano de muestra N", 5, 100, 15, key="N_pe1")
                sigma_pe1 = st.slider("Sigma real", 1.0, 10.0, 4.0, 0.5, key="sig_pe1")

            theta_real = sigma_pe1**2
            n_rep_pe1 = 8000
            rng5 = np.random.default_rng(55)
            muestras_pe1 = rng5.normal(0, sigma_pe1, (n_rep_pe1, N_pe1))
            S2_hat = np.var(muestras_pe1, axis=1, ddof=1)
            S2_til = np.var(muestras_pe1, axis=1, ddof=0)

            fig_pe1 = go.Figure()
            fig_pe1.add_trace(go.Histogram(x=S2_hat, histnorm='probability density', nbinsx=60,
                                           name='S² (insesgado)', opacity=0.6,
                                           marker_color='rgba(33,150,243,0.6)'))
            fig_pe1.add_trace(go.Histogram(x=S2_til, histnorm='probability density', nbinsx=60,
                                           name='S-tilde² (sesgado)', opacity=0.6,
                                           marker_color='rgba(230,57,70,0.6)'))
            fig_pe1.add_vline(x=theta_real, line_dash='solid', line_color='#4CAF50', line_width=3,
                              annotation_text=f"theta={theta_real:.1f}", annotation_font_color='#4CAF50')
            fig_pe1.update_layout(
                barmode='overlay', xaxis_title="Valor del estimador", yaxis_title="Densidad", height=400,
                title=dict(text=f"S² (insesgado) vs S-tilde² (sesgado) — theta=sigma²={theta_real:.1f}",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_pe1)
            fig_pe1.update_xaxes(range=[0, theta_real*3.5])
            st.plotly_chart(fig_pe1, use_container_width=True)

            with col_pe1b:
                sesgo_hat = S2_hat.mean() - theta_real
                sesgo_til = S2_til.mean() - theta_real
                st.markdown(f"**E[S²] empírico:** {S2_hat.mean():.3f} (teórico: {theta_real:.3f})")
                st.markdown(f"**Sesgo de S²:** {sesgo_hat:.4f} ≈ 0 ✓")
                st.markdown("---")
                st.markdown(f"**E[S̃²] empírico:** {S2_til.mean():.3f} (teórico: {theta_real*(N_pe1-1)/N_pe1:.3f})")
                st.markdown(f"**Sesgo de S̃²:** {sesgo_til:.4f} ≈ -theta/N = {-theta_real/N_pe1:.4f} ✓")

        with vis_pe2:
            st.markdown("### Eficiencia: mayor N implica menor varianza")
            st.markdown(
                "Comparamos $\\text{Var}(\\hat{\\theta}_N) = \\sigma_Y^2/N$ para distintos $N$. "
                "Todos los estimadores son insesgados; el de mayor $N$ es más eficiente."
            )
            sigma_pe2 = st.slider("Sigma_Y", 1.0, 15.0, 5.0, 0.5, key="sig_pe2")
            N_vals_eff = [5, 15, 50, 200]
            colors_eff = ['#e63946', '#FF9800', '#2196F3', '#4CAF50']
            theta_eje = sigma_pe2 * 2

            fig_pe2 = go.Figure()
            x_eff = np.linspace(theta_eje - 4*sigma_pe2, theta_eje + 4*sigma_pe2, 500)
            for N_e, col_e in zip(N_vals_eff, colors_eff):
                se = sigma_pe2 / np.sqrt(N_e)
                y_eff = stats.norm.pdf(x_eff, loc=theta_eje, scale=se)
                fig_pe2.add_trace(go.Scatter(x=x_eff, y=y_eff, mode='lines',
                                             name=f'N={N_e}  (sigma/raiz(N)={se:.2f})',
                                             line=dict(color=col_e, width=2.5)))
            fig_pe2.add_vline(x=theta_eje, line_dash='dash', line_color='white', opacity=0.5,
                              annotation_text="theta (verdadero)", annotation_font_color='white')
            fig_pe2.update_layout(
                xaxis_title="Valor del estimador", yaxis_title="Densidad", height=400,
                title=dict(text=f"Distribucion de X-barra para distintos N (sigma={sigma_pe2})",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_pe2)
            st.plotly_chart(fig_pe2, use_container_width=True)
            st.caption("Todos los estimadores están centrados en theta (insesgados). Mayor N → distribución más concentrada → mayor eficiencia.")

        with vis_pe3:
            st.markdown("### ECM = Varianza + Sesgo²")
            st.markdown(
                "Visualizamos la descomposición del ECM para $S^2$ (insesgado) y $\\tilde{S}^2$ (sesgado) "
                "en función de $N$."
            )
            sigma_pe3 = st.slider("Sigma", 1.0, 10.0, 4.0, 0.5, key="sig_pe3")
            theta_pe3 = sigma_pe3**2
            N_range_pe3 = np.arange(5, 101)

            var_hat = 2 * theta_pe3**2 / (N_range_pe3 - 1)
            ecm_hat = var_hat

            var_til = ((N_range_pe3-1)/N_range_pe3)**2 * 2 * theta_pe3**2 / (N_range_pe3-1)
            sesgo2_til = (theta_pe3 / N_range_pe3)**2
            ecm_til = var_til + sesgo2_til

            fig_pe3 = go.Figure()
            fig_pe3.add_trace(go.Scatter(x=N_range_pe3, y=ecm_hat, mode='lines',
                                         name='ECM(S²) = Var(S²)', line=dict(color='#2196F3', width=2.5)))
            fig_pe3.add_trace(go.Scatter(x=N_range_pe3, y=ecm_til, mode='lines',
                                         name='ECM(S-tilde²)', line=dict(color='#e63946', width=2.5, dash='dash')))
            fig_pe3.add_trace(go.Scatter(x=N_range_pe3, y=var_til, mode='lines',
                                         name='Var(S-tilde²)', line=dict(color='#FF9800', width=1.5, dash='dot')))
            fig_pe3.update_layout(
                xaxis_title="Tamano de muestra N", yaxis_title="ECM / Varianza", height=400,
                title=dict(text=f"Descomposicion del ECM (sigma={sigma_pe3}, theta=sigma²={theta_pe3:.1f})",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_pe3)
            st.plotly_chart(fig_pe3, use_container_width=True)
            st.caption(
                "El estimador sesgado S-tilde² tiene menor ECM que S² para N pequeno, "
                "pero ambos convergen a 0 cuando N crece. "
                "Paradoja: un estimador sesgado puede ser preferible en terminos de ECM."
            )


# ═══════════════════════════════════════════════════════════════════════════
# PESTAÑA 5 — EJERCICIO INTEGRADOR
# ═══════════════════════════════════════════════════════════════════════════
with tabs[4]:
    st.markdown("## Ejercicio Integrador — Estimación de retornos de Credicorp (BAP)")
    st.markdown(
        "Este ejercicio aplica **todo el Esquema General de Estimación** (Pasos 0–6) "
        "usando datos reales de retornos mensuales de **Credicorp Ltd. (BAP)**, "
        "la holding financiera peruana que controla el BCP, cotizada en la NYSE. "
        "Trabajamos el **Caso I**: estimar la media cuando la varianza es conocida."
    )

    enunciado_tab, solucion_tab, visual_tab_ej = st.tabs([
        "📋 Enunciado",
        "✅ Solución paso a paso",
        "📊 Visualizaciones",
    ])

    # ── datos del problema ───────────────────────────────────────────────────
    retornos = np.array([
        -8.2, -32.1,  18.4,  12.3,   7.1,  -3.2,
         5.4,   2.1,  -1.8,   3.6,   6.2,   4.8,
        -2.3,  -5.1,   3.9,   1.2,  -4.7,   2.8,
         3.1,  -6.2,  -8.9,  -5.3,  -3.1,  -2.0,
        -4.5,  -1.8,   2.3,  -3.6,   1.9,   3.2,
        -6.1,  -4.2,   5.8,   2.1,  -1.3,   0.7,
         4.2,   6.1,  -2.8,   3.5,   5.2,  -1.6,
         2.8,   1.3,  -0.9,   4.1,   3.7,   2.2,
         1.5,  -2.3,   3.8,   2.1,   0.8,  -1.2,
    ])
    N_ej      = len(retornos)         # 54
    sigma_ej  = 7.2                   # desviación estándar histórica conocida (%)
    mu_hat_ej = retornos.mean()       # 0.2778 %
    alpha_ej  = 0.05                  # nivel de significancia
    conf_ej   = 1 - alpha_ej          # 95%
    z2_ej     = stats.norm.ppf(1 - alpha_ej/2)   # 1.96
    error_std = sigma_ej / np.sqrt(N_ej)
    margen_ej = z2_ej * error_std
    Ti_ej     = mu_hat_ej - margen_ej
    Ts_ej     = mu_hat_ej + margen_ej
    T_obs     = mu_hat_ej / error_std  # valor del estadístico observado

    # ── ENUNCIADO ────────────────────────────────────────────────────────────
    with enunciado_tab:

        st.markdown('<div class="obs-box"><span class="label-obs">Contexto</span>', unsafe_allow_html=True)
        st.markdown(
            "Credicorp (BAP) es el principal grupo financiero del Perú. "
            "Un analista de renta variable quiere estimar el **retorno mensual promedio** "
            "de la acción para evaluar si históricamente genera valor positivo. "
            "Para ello dispone de **54 retornos mensuales** observados entre enero 2020 y junio 2024, "
            "expresados en porcentaje."
        )
        st.markdown(
            "Estudios de largo plazo sobre acciones financieras latinoamericanas en NYSE "
            "establecen que la volatilidad mensual de BAP es **conocida**: $\\sigma = 7.2\\%$."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("### Datos")
        col_d1, col_d2, col_d3 = st.columns(3)
        col_d1.metric("Observaciones (N)", f"{N_ej}")
        col_d2.metric("Sigma conocida", f"{sigma_ej}%")
        col_d3.metric("Nivel de confianza", "95%")

        st.markdown("**Serie de retornos mensuales observados (%):**")
        filas = [retornos[i:i+9] for i in range(0, len(retornos), 9)]
        tabla_str = "| " + " | ".join([f"Obs {i+1}" for i in range(9)]) + " |\n"
        tabla_str += "|" + "---|" * 9 + "\n"
        for fila in filas:
            tabla_str += "| " + " | ".join([f"{v:.1f}" for v in fila]) + " |\n"
        st.markdown(tabla_str)

        st.markdown("---")
        st.markdown("### Incisos")

        st.markdown('<div class="paso-box"><span class="label-paso">Inciso a)</span>', unsafe_allow_html=True)
        st.markdown(
            "Aplica los **Pasos 0, 1 y 2** del Esquema General. "
            "Especifica el modelo, define formalmente la muestra aleatoria e identifica el estimador de $\\theta = \\mu$."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Inciso b)</span>', unsafe_allow_html=True)
        st.markdown(
            "Aplica el **Paso 3**. Halla la distribución muestral de $\\hat{\\theta} = \\bar{X}_N$ "
            "y calcula numéricamente $E[\\hat{\\theta}]$ y $\\text{Var}(\\hat{\\theta})$."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Inciso c)</span>', unsafe_allow_html=True)
        st.markdown(
            "Aplica el **Paso 4**. Define el estadístico pivotal $T$, indica su distribución "
            "y calcula el valor observado $T_{\\text{obs}}$ con los datos."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Inciso d)</span>', unsafe_allow_html=True)
        st.markdown(
            "Aplica el **Paso 5**. Construye el intervalo de confianza al **95%** para $\\mu$ "
            "e interprétalo en el contexto financiero."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Inciso e)</span>', unsafe_allow_html=True)
        st.markdown(
            "Aplica el **Paso 6**. Calcula el margen de error e interpreta qué significa "
            "para el analista."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Inciso f) — Propiedades del estimador</span>', unsafe_allow_html=True)
        st.markdown(
            "Demuestra que $\\hat{\\theta} = \\bar{X}_N$ es un estimador **insesgado** de $\\mu$ "
            "y calcula su ECM. ¿Qué tipo de estimador es en términos de eficiencia?"
        )
        st.markdown("</div>", unsafe_allow_html=True)

    # ── SOLUCIÓN ─────────────────────────────────────────────────────────────
    with solucion_tab:

        section("Inciso a) — Pasos 0, 1 y 2")

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 0 — Modelo</span>', unsafe_allow_html=True)
        st.markdown(
            "El retorno mensual de BAP sigue una distribución normal con media desconocida "
            "y varianza conocida:"
        )
        st.latex(r"Y \;\sim\; \mathcal{N}(\theta,\;\sigma^2), \qquad \theta = \mu \text{ desconocido},\quad \sigma^2 = (7.2\%)^2 \text{ conocido}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 1 — Muestra aleatoria</span>', unsafe_allow_html=True)
        st.markdown(
            "Los 54 retornos observados son realizaciones de variables aleatorias "
            "$(X_1, X_2, \\ldots, X_{54})$ donde:"
        )
        st.markdown("- **i)** Cada $X_j \\sim \\mathcal{N}(\\theta, \\sigma^2)$ — misma distribución que la población.")
        st.markdown("- **ii)** $(X_1, \\ldots, X_{54})$ son **independientes** — retornos de distintos meses.")
        st.markdown("Es decir, $(X_1, \\ldots, X_{54})$ es una muestra **i.i.d.** $\\mathcal{N}(\\theta, \\sigma^2)$.")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 2 — Estimador</span>', unsafe_allow_html=True)
        st.markdown("El estimador natural de $\\theta = \\mu$ es la **media muestral**:")
        st.latex(r"\hat{\theta} = \bar{X}_N = \frac{1}{N}\sum_{j=1}^N X_j = \frac{1}{54}\sum_{j=1}^{54} X_j")
        st.markdown(
            "$\\hat{\\theta}$ es una **variable aleatoria** — su valor cambia de muestra en muestra. "
            "Con los datos observados, su realización es:"
        )
        st.latex(rf"\hat{{\theta}}_{{obs}} = \bar{{x}}_{{54}} = \frac{{1}}{{54}}\sum_{{j=1}}^{{54}} x_j = {mu_hat_ej:.4f}\%")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")
        section("Inciso b) — Paso 3: Distribución muestral")

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 3 — Distribución muestral</span>', unsafe_allow_html=True)
        st.markdown(
            "Como $(X_1, \\ldots, X_N)$ es i.i.d. $\\mathcal{N}(\\theta, \\sigma^2)$, "
            "$\\hat{\\theta}$ es combinación lineal de normales independientes. "
            "Por el Flash Card (suma de normales independientes):"
        )
        st.latex(r"\hat{\theta} = \bar{X}_N \;\sim\; \mathcal{N}\!\left(\theta,\;\frac{\sigma^2}{N}\right)")
        st.markdown("**Numéricamente:**")
        st.latex(rf"E[\hat{{\theta}}] = \theta = \mu \quad \text{{(desconocido)}}")
        st.latex(
            rf"\text{{Var}}(\hat{{\theta}}) = \frac{{\sigma^2}}{{N}} = "
            rf"\frac{{({sigma_ej})^2}}{{{N_ej}}} = "
            rf"\frac{{{sigma_ej**2:.2f}}}{{{N_ej}}} = {sigma_ej**2/N_ej:.4f}\%^2"
        )
        st.latex(
            rf"\Rightarrow\quad \hat{{\theta}} \;\sim\; "
            rf"\mathcal{{N}}\!\left(\theta,\; {sigma_ej**2/N_ej:.4f}\right), "
            rf"\quad \text{{es decir, }}\quad "
            rf"\hat{{\theta}} \;\sim\; \mathcal{{N}}\!\left(\theta,\; ({error_std:.4f}\%)^2\right)"
        )
        st.markdown(
            f"> El error estándar del estimador es $\\sigma/\\sqrt{{N}} = {sigma_ej}/{np.sqrt(N_ej):.4f} = {error_std:.4f}\\%$. "
            "A mayor $N$, menor dispersión del estimador alrededor del verdadero $\\mu$."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")
        section("Inciso c) — Paso 4: Estadístico pivotal")

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 4 — Estadístico pivotal</span>', unsafe_allow_html=True)
        st.markdown(
            "Estandarizamos $\\hat{\\theta} \\sim \\mathcal{N}(\\theta, \\sigma^2/N)$ para eliminar la dependencia en $\\theta$:"
        )
        st.latex(r"T = \frac{\hat{\theta} - \theta}{\sigma/\sqrt{N}} \;\sim\; \mathcal{N}(0,1) = F_T")
        st.markdown(
            "La distribución de $T$ es $\\mathcal{N}(0,1)$ **independientemente del valor de $\\theta$**. "
            "Esto es lo que hace a $T$ un estadístico pivotal."
        )
        st.markdown("**Valor observado del estadístico:**")
        st.markdown(
            "Con los datos, sustituimos $\\hat{\\theta}_{obs} = "
            f"{mu_hat_ej:.4f}\\%$ y asumimos provisionalmente $\\theta = 0$ (hipótesis nula: retorno medio nulo):"
        )
        st.latex(
            rf"T_{{obs}} = \frac{{\hat{{\theta}}_{{obs}} - 0}}{{\sigma/\sqrt{{N}}}} = "
            rf"\frac{{{mu_hat_ej:.4f}}}{{{error_std:.4f}}} = {T_obs:.4f}"
        )
        st.markdown(
            f"> $T_{{obs}} = {T_obs:.4f}$ es un valor **pequeño** en términos de la $\\mathcal{{N}}(0,1)$, "
            "lo que sugiere que la evidencia para rechazar $\\mu = 0$ es débil."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")
        section("Inciso d) — Paso 5: Intervalo de confianza al 95%")

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 5 — Intervalo de confianza</span>', unsafe_allow_html=True)
        st.markdown(
            "Buscamos $[T_i, T_s]$ tal que $P(T_i \\leq \\theta \\leq T_s) = 0.95$. "
            "Con $\\alpha = 0.05$ y $T \\sim \\mathcal{N}(0,1)$:"
        )
        st.markdown("**Paso d.1** — Hallar los cuantiles $z_1$ y $z_2$:")
        st.latex(
            rf"\Phi_Z(z_1) = \frac{{\alpha}}{{2}} = 0.025 \;\Rightarrow\; z_1 = -1.96, "
            rf"\qquad \Phi_Z(z_2) = 0.975 \;\Rightarrow\; z_2 = 1.96"
        )
        st.markdown("**Paso d.2** — Escribir la probabilidad en términos de $T$:")
        st.latex(r"P(-1.96 \leq T \leq 1.96) = 0.95")
        st.latex(r"P\!\left(-1.96 \leq \frac{\hat{\theta} - \theta}{\sigma/\sqrt{N}} \leq 1.96\right) = 0.95")
        st.markdown("**Paso d.3** — Despejar $\\theta$:")
        st.latex(r"P\!\left(\hat{\theta} - 1.96\cdot\frac{\sigma}{\sqrt{N}} \;\leq\; \theta \;\leq\; \hat{\theta} + 1.96\cdot\frac{\sigma}{\sqrt{N}}\right) = 0.95")
        st.markdown("**Paso d.4** — Sustituir con los datos observados:")
        st.latex(
            rf"T_i = {mu_hat_ej:.4f} - 1.96 \times {error_std:.4f} = "
            rf"{mu_hat_ej:.4f} - {margen_ej:.4f} = {Ti_ej:.4f}\%"
        )
        st.latex(
            rf"T_s = {mu_hat_ej:.4f} + 1.96 \times {error_std:.4f} = "
            rf"{mu_hat_ej:.4f} + {margen_ej:.4f} = {Ts_ej:.4f}\%"
        )
        st.markdown("**Resultado:**")
        st.latex(rf"IC_{{95\%}}(\mu) = [{Ti_ej:.4f}\%,\; {Ts_ej:.4f}\%]")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="obs-box"><span class="label-obs">Interpretación financiera</span>', unsafe_allow_html=True)
        st.markdown(
            f"Con un nivel de confianza del 95%, el retorno mensual promedio de BAP se encuentra "
            f"entre **{Ti_ej:.2f}%** y **{Ts_ej:.2f}%**. "
            f"Dado que el intervalo **incluye el cero**, no tenemos evidencia suficiente "
            f"(al 95% de confianza) para afirmar que el retorno promedio es positivo. "
            "El intervalo es relativamente amplio: refleja la alta volatilidad de la acción "
            f"($\\sigma = {sigma_ej}\\%$) y el tamaño de muestra moderado ($N = {N_ej}$)."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")
        section("Inciso e) — Paso 6: Margen de error")

        st.markdown('<div class="paso-box"><span class="label-paso">Paso 6 — Margen de error</span>', unsafe_allow_html=True)
        st.markdown(
            "El margen de error es el $\\varepsilon > 0$ tal que $P(|\\hat{\\theta} - \\theta| \\leq \\varepsilon) = 0.95$."
        )
        st.latex(
            rf"\varepsilon = z_2 \cdot \frac{{\sigma}}{{\sqrt{{N}}}} = "
            rf"1.96 \times \frac{{{sigma_ej}}}{{\sqrt{{{N_ej}}}}} = "
            rf"1.96 \times {error_std:.4f} = {margen_ej:.4f}\%"
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="obs-box"><span class="label-obs">Interpretación financiera</span>', unsafe_allow_html=True)
        st.markdown(
            f"El analista puede afirmar con **95% de confianza** que su estimación "
            f"$\\hat{{\\mu}} = {mu_hat_ej:.2f}\\%$ se aleja del retorno promedio verdadero $\\mu$ "
            f"en **no más de {margen_ej:.2f} puntos porcentuales**. "
            f"Para reducir este margen a la mitad (≈ {margen_ej/2:.2f}%), "
            f"necesitaría cuadruplicar la muestra a $N \\approx {4*N_ej}$ observaciones."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")
        section("Inciso f) — Propiedades del estimador")

        st.markdown('<div class="paso-box"><span class="label-paso">Insesgadez</span>', unsafe_allow_html=True)
        st.markdown("**Demostración:**")
        st.latex(
            r"E[\hat{\theta}] = E\!\left[\frac{1}{N}\sum_{j=1}^N X_j\right] "
            r"= \frac{1}{N}\sum_{j=1}^N E[X_j] = \frac{1}{N}(N\theta) = \theta"
        )
        st.markdown(
            "Luego $B(\\hat{\\theta}) = E[\\hat{\\theta}] - \\theta = 0$. "
            "El estimador es **insesgado**. $\\blacksquare$"
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="paso-box"><span class="label-paso">ECM</span>', unsafe_allow_html=True)
        st.markdown("Por el Teorema 2 (descomposición del ECM) y como $B(\\hat{\\theta}) = 0$:")
        st.latex(
            r"\text{ECM}(\hat{\theta}) = \text{Var}(\hat{\theta}) + (B(\hat{\theta}))^2 "
            r"= \text{Var}(\hat{\theta}) + 0 = \frac{\sigma^2}{N}"
        )
        st.latex(
            rf"\text{{ECM}}(\hat{{\theta}}) = \frac{{({sigma_ej})^2}}{{{N_ej}}} = {sigma_ej**2/N_ej:.4f}\%^2"
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="prop-box"><span class="label-prop">Eficiencia — EIO</span>', unsafe_allow_html=True)
        st.markdown(
            "La media muestral $\\bar{X}_N$ es el **Estimador Insesgado Óptimo (EIO)** de $\\mu$ "
            "cuando la población es normal. Esto significa que, entre todos los estimadores insesgados "
            "de $\\mu$, $\\bar{X}_N$ tiene la **menor varianza posible**."
        )
        st.markdown(
            "Intuición: cualquier otro estimador insesgado que use los $N$ datos "
            "tendrá varianza mayor o igual a $\\sigma^2/N$."
        )
        st.markdown("</div>", unsafe_allow_html=True)

    # ── VISUALIZACIONES ──────────────────────────────────────────────────────
    with visual_tab_ej:
        st.markdown("## Visualizaciones del ejercicio")

        vis_ej1, vis_ej2, vis_ej3 = st.tabs([
            "Serie de retornos",
            "Distribución muestral y estadístico",
            "Intervalo de confianza interactivo",
        ])

        with vis_ej1:
            st.markdown("### Retornos mensuales de Credicorp (BAP) — 2020 a 2024")
            st.markdown(
                "Observa la serie de retornos. La línea roja punteada marca el cero: "
                "meses por encima son retornos positivos, por debajo son negativos."
            )
            meses = list(range(1, N_ej + 1))
            colores_ret = ['#4CAF50' if r >= 0 else '#e63946' for r in retornos]

            fig_ej1 = go.Figure()
            fig_ej1.add_trace(go.Bar(
                x=meses, y=retornos, name='Retorno mensual (%)',
                marker_color=colores_ret, opacity=0.85
            ))
            fig_ej1.add_hline(y=0, line_color='white', line_width=1, line_dash='dot')
            fig_ej1.add_hline(y=mu_hat_ej, line_color='#FF9800', line_width=2.5, line_dash='dash',
                              annotation_text=f"Media muestral = {mu_hat_ej:.2f}%",
                              annotation_font_color='#FF9800', annotation_position='top left')
            fig_ej1.update_layout(
                xaxis_title="Mes (1 = enero 2020)",
                yaxis_title="Retorno mensual (%)",
                height=420,
                title=dict(text="Retornos mensuales BAP (N=54). Verde = positivo, Rojo = negativo",
                           font=dict(color='white', size=13)),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_ej1)
            st.plotly_chart(fig_ej1, use_container_width=True)

            col_s1, col_s2, col_s3, col_s4 = st.columns(4)
            col_s1.metric("Media muestral", f"{mu_hat_ej:.4f}%")
            col_s2.metric("Desv. muestral", f"{retornos.std():.4f}%")
            col_s3.metric("Sigma conocida", f"{sigma_ej}%")
            col_s4.metric("Meses positivos", f"{(retornos > 0).sum()} / {N_ej}")

        with vis_ej2:
            st.markdown("### Distribución muestral de X̄ y posición del estimador observado")
            st.markdown(
                "La distribución muestral de $\\hat{\\theta} = \\bar{X}_N$ es $\\mathcal{N}(\\theta, \\sigma^2/N)$. "
                "Como $\\theta$ es desconocido, la graficamos centrada en la media observada. "
                "La curva muestra cuán preciso es el estimador."
            )

            x_dm = np.linspace(mu_hat_ej - 4*error_std, mu_hat_ej + 4*error_std, 500)
            y_dm = stats.norm.pdf(x_dm, loc=mu_hat_ej, scale=error_std)

            # región del IC
            mask_ic = (x_dm >= Ti_ej) & (x_dm <= Ts_ej)

            fig_ej2 = go.Figure()
            fig_ej2.add_trace(go.Scatter(
                x=np.concatenate([[Ti_ej], x_dm[mask_ic], [Ts_ej]]),
                y=np.concatenate([[0], y_dm[mask_ic], [0]]),
                fill='toself', fillcolor='rgba(33,150,243,0.20)',
                line=dict(color='rgba(0,0,0,0)'), name='IC 95%'
            ))
            fig_ej2.add_trace(go.Scatter(
                x=x_dm, y=y_dm, mode='lines',
                name=f'Dist. muestral X-barra ~ N(mu, {error_std:.4f}²)',
                line=dict(color='#2196F3', width=3)
            ))
            fig_ej2.add_vline(x=mu_hat_ej, line_color='#FF9800', line_width=2.5,
                              annotation_text=f"X-barra obs = {mu_hat_ej:.4f}%",
                              annotation_font_color='#FF9800')
            fig_ej2.add_vline(x=Ti_ej, line_dash='dash', line_color='#e63946', line_width=1.5,
                              annotation_text=f"Ti = {Ti_ej:.2f}%",
                              annotation_font_color='#e63946')
            fig_ej2.add_vline(x=Ts_ej, line_dash='dash', line_color='#e63946', line_width=1.5,
                              annotation_text=f"Ts = {Ts_ej:.2f}%",
                              annotation_font_color='#e63946')
            fig_ej2.add_vline(x=0, line_dash='dot', line_color='white', opacity=0.5,
                              annotation_text="mu=0", annotation_font_color='white')
            fig_ej2.update_layout(
                xaxis_title="Retorno mensual promedio (%)",
                yaxis_title="Densidad",
                height=420,
                title=dict(
                    text=f"Distribucion muestral de X-barra (sigma/raiz(N) = {error_std:.4f}%). IC 95% sombreado.",
                    font=dict(color='white', size=13)
                ),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_ej2)
            st.plotly_chart(fig_ej2, use_container_width=True)

            st.markdown(
                f"El intervalo de confianza al 95% es $[{Ti_ej:.2f}\\%,\\; {Ts_ej:.2f}\\%]$. "
                f"El cero (valor $\\mu=0$) queda **dentro** del intervalo, "
                "lo que confirma que no hay evidencia suficiente para descartar un retorno promedio nulo."
            )

            # estadístico pivotal N(0,1)
            st.markdown("---")
            st.markdown("### Estadístico pivotal T ~ N(0,1) y valor observado")
            x_z = np.linspace(-4, 4, 500)
            y_z2 = stats.norm.pdf(x_z)
            mask_cola_iz = x_z <= -z2_ej
            mask_cola_de = x_z >= z2_ej

            fig_ej3 = go.Figure()
            # colas de rechazo
            for mask_c, label in [(mask_cola_iz, 'Rechazo izq.'), (mask_cola_de, 'Rechazo der.')]:
                fig_ej3.add_trace(go.Scatter(
                    x=x_z[mask_c], y=y_z2[mask_c],
                    fill='tozeroy', fillcolor='rgba(230,57,70,0.25)',
                    line=dict(color='rgba(0,0,0,0)'), name=label, showlegend=(label == 'Rechazo izq.')
                ))
            fig_ej3.add_trace(go.Scatter(x=x_z, y=y_z2, mode='lines',
                                         name='N(0,1)', line=dict(color='white', width=2)))
            fig_ej3.add_vline(x=T_obs, line_color='#FF9800', line_width=3,
                              annotation_text=f"T_obs = {T_obs:.3f}",
                              annotation_font_color='#FF9800')
            fig_ej3.add_vline(x=-z2_ej, line_dash='dash', line_color='#e63946',
                              annotation_text=f"z1 = {-z2_ej:.2f}", annotation_font_color='#e63946')
            fig_ej3.add_vline(x=z2_ej, line_dash='dash', line_color='#e63946',
                              annotation_text=f"z2 = {z2_ej:.2f}", annotation_font_color='#e63946')
            fig_ej3.update_layout(
                xaxis_title="T", yaxis_title="f(T)", height=380,
                title=dict(
                    text=f"T_obs = {T_obs:.3f} cae dentro de la region de no rechazo [-1.96, 1.96]",
                    font=dict(color='white', size=13)
                ),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_ej3)
            st.plotly_chart(fig_ej3, use_container_width=True)

        with vis_ej3:
            st.markdown("### Efecto del tamaño de muestra N sobre el intervalo de confianza")
            st.markdown(
                "Fijamos $\\hat{\\theta}_{obs} = " + f"{mu_hat_ej:.4f}\\%$"
                " y $\\sigma = " + f"{sigma_ej}\\%$. "
                "Observa cómo el IC se estrecha al aumentar $N$."
            )
            N_slider = st.slider("Tamaño de muestra N", 10, 300, N_ej, 5, key="N_ej_slider")
            conf_slider = st.slider("Nivel de confianza", 0.80, 0.99, 0.95, 0.01, key="conf_ej_slider")

            z2_sl = stats.norm.ppf(1 - (1 - conf_slider)/2)
            err_sl = sigma_ej / np.sqrt(N_slider)
            marg_sl = z2_sl * err_sl
            Ti_sl = mu_hat_ej - marg_sl
            Ts_sl = mu_hat_ej + marg_sl

            x_sl = np.linspace(mu_hat_ej - 4*sigma_ej/np.sqrt(10),
                               mu_hat_ej + 4*sigma_ej/np.sqrt(10), 500)
            y_sl = stats.norm.pdf(x_sl, loc=mu_hat_ej, scale=err_sl)

            fig_sl = go.Figure()
            mask_sl = (x_sl >= Ti_sl) & (x_sl <= Ts_sl)
            fig_sl.add_trace(go.Scatter(
                x=np.concatenate([[Ti_sl], x_sl[mask_sl], [Ts_sl]]),
                y=np.concatenate([[0], y_sl[mask_sl], [0]]),
                fill='toself', fillcolor='rgba(33,150,243,0.25)',
                line=dict(color='rgba(0,0,0,0)'), name=f'IC {conf_slider*100:.0f}%'
            ))
            fig_sl.add_trace(go.Scatter(x=x_sl, y=y_sl, mode='lines',
                                        name=f'X-barra ~ N(mu, ({err_sl:.3f})²)',
                                        line=dict(color='#2196F3', width=3)))
            fig_sl.add_vline(x=mu_hat_ej, line_color='#FF9800', line_width=2,
                             annotation_text=f"X-barra = {mu_hat_ej:.2f}%",
                             annotation_font_color='#FF9800')
            fig_sl.add_vline(x=0, line_dash='dot', line_color='white', opacity=0.4,
                             annotation_text="0%", annotation_font_color='white')
            fig_sl.add_vline(x=Ti_sl, line_dash='dash', line_color='#e63946', line_width=1.5)
            fig_sl.add_vline(x=Ts_sl, line_dash='dash', line_color='#e63946', line_width=1.5)
            fig_sl.update_layout(
                xaxis_title="Retorno mensual promedio (%)",
                yaxis_title="Densidad",
                height=400,
                title=dict(
                    text=f"IC {conf_slider*100:.0f}%: [{Ti_sl:.3f}%, {Ts_sl:.3f}%]  |  Margen = {marg_sl:.3f}%  |  N={N_slider}",
                    font=dict(color='white', size=13)
                ),
                **PLOTLY_LAYOUT
            )
            apply_grid(fig_sl)
            st.plotly_chart(fig_sl, use_container_width=True)

            col_r1, col_r2, col_r3 = st.columns(3)
            col_r1.metric("Error estándar sigma/raiz(N)", f"{err_sl:.4f}%")
            col_r2.metric("Margen de error", f"{marg_sl:.4f}%")
            zero_inside = Ti_sl <= 0 <= Ts_sl
            col_r3.metric("¿El cero está en el IC?", "Sí ✓" if zero_inside else "No ✗",
                          delta="No se rechaza mu=0" if zero_inside else "Se rechaza mu=0",
                          delta_color="off" if zero_inside else "inverse")

            st.markdown(
                "> **Observación:** desliza $N$ hacia la derecha. "
                "En algún momento el cero quedará **fuera** del IC: "
                f"a partir de $N \\approx {int((z2_sl * sigma_ej / abs(mu_hat_ej))**2) + 1}$ "
                f"observaciones (con este nivel de confianza), la evidencia es suficiente para "
                "afirmar que el retorno promedio es distinto de cero."
            )
