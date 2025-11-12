import gradio as gr

def calcular_risco_quimico(substancias, concentracoes, limites):
    try:
        substancias = [s.strip() for s in substancias.split(",")]
        concentracoes = [float(c.strip()) for c in concentracoes.split(",")]
        limites = [float(l.strip()) for l in limites.split(",")]

        if not (len(substancias) == len(concentracoes) == len(limites)):
            return "⚠️ Erro: o número de substâncias, concentrações e limites deve ser igual."

        soma = 0
        resultados = []
        for s, c, l in zip(substancias, concentracoes, limites):
            proporcao = c / l
            soma += proporcao
            resultados.append(f"{s}: {c} / {l} = {proporcao:.2f}")

        status = "✅ A exposição está dentro do limite permitido." if soma <= 1 else "❌ Exposição acima do limite tolerado!"
        cor = "green" if soma <= 1 else "red"

        return (
            "📊 **Resultados individuais:**\n" +
            "\n".join(resultados) +
            f"\n\n🔹 **Soma das proporções:** {soma:.2f}\n\n"
            f"<span style='color:{cor}; font-weight:bold'>{status}</span>"
        )
    except ValueError:
        return "⚠️ Erro: verifique se os valores numéricos foram inseridos corretamente."


with gr.Blocks(theme=gr.themes.Soft(primary_hue='blue', secondary_hue='gray')) as app:
    gr.Markdown(
        '# 🧪 Simulador de Risco Químico  \nFerramenta interativa baseada na **NR-15 Anexo 11**, desenvolvida para técnicos e engenheiros de segurança.'
    )

    with gr.Tab('🧮 Simulador'):
        gr.Markdown(
            'Preencha os campos abaixo com as substâncias e seus respectivos valores medidos.\n\n➡️ Separe **vários valores com vírgula (,)** e mantenha a mesma quantidade em cada campo.'
        )

        substancias = gr.Textbox(label='Substâncias', placeholder='Ex: Tolueno, Benzeno, Xileno')
        concentracoes = gr.Textbox(label='Concentrações medidas (mg/m³)', placeholder='Ex: 50, 20, 30')
        limites = gr.Textbox(label='Limites de tolerância (mg/m³)', placeholder='Ex: 100, 10, 50')

        botao = gr.Button('Calcular risco', variant='primary')
        saida = gr.Markdown()

        botao.click(
            fn=calcular_risco_quimico,
            inputs=[substancias, concentracoes, limites],
            outputs=saida
        )

    with gr.Tab('📘 Ajuda e Interpretação'):
        gr.Markdown(
            '## 📖 Como interpretar os resultados\n\n'
            'O simulador utiliza a **soma das proporções** entre as concentrações medidas (C) e os limites de tolerância (L).\n\n'
            '\[ Soma = C1/L1 + C2/L2 + ... + Cn/Ln \]\n\n'
            '### 🔹 Interpretação:\n'
            '- Se **Soma ≤ 1** → Exposição **dentro do limite permitido** ✅\n'
            '- Se **Soma > 1** → Exposição **acima do limite tolerado** ❌\n\n'
            '### 💡 Exemplo:\n'
            '| Substância | Concentração (mg/m³) | Limite (mg/m³) | C/L |\n'
            '|-------------|---------------------|----------------|-----|\n'
            '| Tolueno     | 50                  | 100            | 0.50 |\n'
            '| Benzeno     | 20                  | 10             | 2.00 |\n'
            '| Xileno      | 30                  | 50             | 0.60 |\n\n'
            '**Soma = 0.5 + 2.0 + 0.6 = 3.1 → Exposição acima do limite tolerado ❌**\n\n'
            '---\n⚙️ Dica: Use esta ferramenta como apoio rápido, mas sempre confirme com a legislação vigente e o PPRA/PGRO da empresa.'
        )

if __name__ == '__main__':
    app.launch()
