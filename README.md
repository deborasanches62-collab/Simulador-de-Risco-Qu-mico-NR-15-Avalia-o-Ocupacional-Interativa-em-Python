# 🧪 Simulador de Risco Químico (NR-15 Anexo 11)

Ferramenta desenvolvida em **Python + Gradio** para auxiliar técnicos e engenheiros de segurança na avaliação de risco químico ocupacional.

---

## 🚀 Como usar

### 1. Instalar dependências

```bash
pip install gradio
```

### 2. Executar

```bash
python app.py
```

O navegador abrirá automaticamente no endereço local (ex: http://127.0.0.1:7860).

---

## 🧩 Funcionalidades

- **Aba “Simulador”** → Calcula automaticamente a soma das proporções C/L.  
- **Aba “Ajuda e Interpretação”** → Explica o significado dos resultados e traz exemplos práticos.  
- Interface simples, moderna e em português.  

---

## 💡 Exemplo de uso

**Entrada:**
```
Substâncias: Tolueno, Benzeno, Xileno
Concentrações: 50, 20, 30
Limites: 100, 10, 50
```

**Saída:**
```
Tolueno: 50 / 100 = 0.50
Benzeno: 20 / 10 = 2.00
Xileno: 30 / 50 = 0.60

Soma das proporções: 3.10
❌ Exposição acima do limite tolerado!
```

---

## 🧱 Melhorias futuras

- Adicionar campo para tempo de exposição ponderado.  
- Exportar relatório em PDF.  
- Integrar com banco de dados de limites da ACGIH.  

---

👩‍🔧 Desenvolvido por **Débora da Silva Sanches**  
Para profissionais de **Segurança do Trabalho**, com foco em praticidade e usabilidade.
