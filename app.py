import streamlit as st
from google import genai
import re
import streamlit.components.v1 as components

# Configuração da página
st.set_page_config(page_title="Gerador de E-mails Inteligente", page_icon="💼", layout="centered")

st.title("💼 Gerador de E-mails Inteligente (Alta Performance)")
st.markdown("A IA vai ler o seu briefing bruto e transformá-lo em um e-mail corporativo perfeito.")

st.divider()

# --- CONFIGURAÇÃO DA API KEY CONFIGURADA ---
API_KEY = "AQ.Ab8RN6KZdOWDtVxim_Jlx3LQDx6esx8GosHdqYLGejeApT3LSg"

# --- CAMPOS DE ENTRADA ---
col1, col2 = st.columns(2)

with col1:
    tratamento = st.selectbox(
        "Tratamento",
        ["Prezado", "Prezada", "Caro", "Cara", "Olá"]
    )
    nome_cliente = st.text_input("Nome do Cliente", placeholder="Ex: Paulo Guiomar")

with col2:
    formalidade = st.selectbox(
        "Nível de Formalidade/Tom",
        ["Altamente Formal", "Corporativo Padrão", "Cordial/Amigável"]
    )
    encerramento = st.selectbox(
        "Fechamento",
        ["Cordialmente,", "Atenciosamente,", "Ficamos à disposição,"]
    )

email_recebido = st.text_area(
    "E-mail recebido do cliente (Opcional)", 
    placeholder="Cole aqui o e-mail que o cliente mandou, se houver...",
    height=100
)

briefing = st.text_area(
    "O que precisamos responder ou dizer? (Briefing Bruto)", 
    placeholder="Ex: Responder a indicar o recebimento do email e que estamos a preparar a proposta",
    height=120
)

st.divider()

# --- GERADOR LOCAL AUXILIAR (BONECO RESERVA REVISADO) ---
def gerador_local_seguro(tratamento, nome_cliente, formalidade, encerramento, email_recebido, briefing):
    # Limpeza profunda de comandos imperativos para o backup
    miolo = briefing.lower()
    miolo = re.sub(r'(quero que você |quero que vc |responda que |indique que |responder a indicar o |responder que |indicar que |responder a |dizer que )', '', miolo)
    miolo = miolo.strip().capitalize()

    if formalidade == "Altamente Formal":
        assunto = "Alinhamento Estratégico e Próximos Passos"
        corpo_completo = f"{tratamento} {nome_cliente},\n\nGostaria de expressar nossa satisfação em colaborar com sua organização.\n\nConfirmamos o recebimento de suas especificações e gostaríamos de informar que nossa equipe já se encontra dedicada à elaboração da respectiva proposta técnica e comercial, visando garantir o padrão de excelência requerido.\n\nFicamos no aguardo de sua validação assim que os documentos forem submetidos. Caso necessite de qualquer ajuste ou esclarecimento prévio, estamos inteiramente à disposição.\n\n{encerramento}"
    
    elif formalidade == "Corporativo Padrão":
        assunto = "Recebimento de Informações e Próximos Passos"
        corpo_completo = f"{tratamento} {nome_cliente},\n\nObrigado pelo seu contato e pelo envio das informações.\n\nConfirmamos que o seu e-mail foi recebido com sucesso. Informamos que já estamos trabalhando na preparação da proposta solicitada para dar o andamento adequado ao processo.\n\nAgradecemos a parceria e nos colocamos à disposição para sanar qualquer dúvida.\n\n{encerramento}"
    
    else: 
        assunto = "Confirmado! Próximos passos do nosso projeto"
        corpo_completo = f"Olá, {nome_cliente}!\n\nTudo bem? Muito obrigado pelo envio do e-mail e pelos detalhes!\n\nPassando apenas para confirmar que recebemos tudo certinho. Nossa equipe já está focada em estruturar a proposta para você com prioridade.\n\nQualquer novidade ou se precisar mudar algo, é só me dar um toque por aqui. Combinado?\n\n{encerramento}"

    return assunto, corpo_completo


# --- LÓGICA PRINCIPAL DE DISPARO ---
if st.button("🚀 Gerar E-mail Perfeito Automatizado", type="primary"):
    if not nome_cliente or not briefing:
        st.error("⚠️ Por favor, preencha o Nome do Cliente e o Briefing.")
    else:
        with st.spinner("Processando engenharia de linguagem profissional..."):
            assunto_final = ""
            corpo_final = ""
            usou_backup = False
            
            try:
                client = genai.Client(api_key=API_KEY)
                
                prompt = f"""
                Você é um assistente corporativo de alta performance e um redator de e-mails extremamente habilidoso.
                Sua tarefa é redigir um e-mail profissional com base nas diretrizes abaixo.

                --- DIRETRIZES DE FORMATAÇÃO E CONTEÚDO ---
                1. Sua resposta deve conter estritamente duas partes separadas por uma quebra de linha:
                   A primeira linha deve conter apenas o assunto iniciando com "Assunto: [Texto do Assunto]"
                   O restante deve ser o corpo do e-mail, iniciando na saudação e terminando estritamente no encerramento.
                2. NUNCA inclua comandos brutos do usuário como "quero que você indique", "indicar que", "responder que". Reescreva a intenção de forma natural, oculta e fluida.
                3. NUNCA coloque seu nome, nomes de terceiros não autorizados ou placeholders (como "[Seu Nome]"). Termine o e-mail rigorosamente na palavra do encerramento fornecido.
                4. Adapte o vocabulário ao nível de formalidade exigido.

                --- DADOS DO DESTINATÁRIO E TOM ---
                - Tratamento inicial: {tratamento}
                - Nome do Destinatário: {nome_cliente}
                - Nível de Formalidade/Tom: {formalidade}
                - Encerramento escolhido: {encerramento}

                --- CONTEXTO E INSTRUÇÕES ---
                - E-mail que recebemos do cliente (se houver): \"\"\"{email_recebido}\"\"\"
                - Briefing Bruto de Resposta: \"\"\"{briefing}\"\"\"
                """

                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=prompt,
                )
                
                texto_ia = response.text.strip()
                
                # Divisão precisa de Assunto e Corpo
                linhas = texto_ia.split('\n')
                if "assunto:" in linhas[0].lower():
                    assunto_final = linhas[0].replace("Assunto:", "").replace("assunto:", "").strip()
                    corpo_final = "\n".join(linhas[1:]).strip()
                else:
                    assunto_final = "Alinhamento Estratégico e Próximos Passos"
                    corpo_final = texto_ia
                
            except Exception as e:
                assunto_final, corpo_final = gerador_local_seguro(tratamento, nome_cliente, formalidade, encerramento, email_recebido, briefing)
                usou_backup = True

            # --- EXIBIÇÃO DO RESULTADO SEPARADO ---
            if usou_backup:
                st.success("✨ E-mail gerado com sucesso via Engine Local!")
            else:
                st.success("✨ E-mail gerado com sucesso via Cloud IA!")
                
            # Campo exclusivo para o Assunto
            st.text_input("Assunto do E-mail:", value=assunto_final, key="campo_assunto")
            
            # Campo exclusivo para a Mensagem (Sem nome no final)
            st.text_area("Mensagem (Corpo do E-mail):", value=corpo_final, height=320, key="campo_corpo")
            
            # --- BOTÃO DE CÓPIA EXCLUSIVA DA MENSAGEM ---
            texto_js = corpo_final.replace("`", "\\`").replace("'", "\\'").replace('"', '\\"')
            
            botao_copiar_html = f"""
            <button id="copy-btn" style="
                width: 100%;
                background-color: #28a745;
                color: white;
                border: none;
                padding: 10px 20px;
                font-size: 16px;
                border-radius: 5px;
                cursor: pointer;
                font-weight: bold;
                box-shadow: 0px 2px 4px rgba(0,0,0,0.1);
                transition: background-color 0.3s;
            ">📋 Copiar Apenas a Mensagem (Pronto para o Outlook)</button>

            <script>
            document.getElementById('copy-btn').addEventListener('click', function() {{
                const texto = `{texto_js}`;
                navigator.clipboard.writeText(texto).then(function() {{
                    const btn = document.getElementById('copy-btn');
                    btn.innerText = '✅ Mensagem Copiada!';
                    btn.style.backgroundColor = '#155724';
                    setTimeout(function() {{
                        btn.innerText = '📋 Copiar Apenas a Mensagem (Pronto para o Outlook)';
                        btn.style.backgroundColor = '#28a745';
                    }}, 2000);
                }}).catch(function(err) {{
                    alert('Erro ao copiar texto: ', err);
                }});
            }});
            </script>
            """
            components.html(botao_copiar_html, height=50)