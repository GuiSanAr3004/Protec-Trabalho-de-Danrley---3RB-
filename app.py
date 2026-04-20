import streamlit as st
from groq import Groq

#Definição do layout da pagina
st.set_page_config(page_title="Proteção Contra Golpes", layout= "centered")

#login do site
def login(usuario, senha):
    try:
        with open("usuarios.txt", "r") as login:
            for linha in login:
                dados = linha.strip().split(":")
                if len(dados) == 2:
                    validar_usuario, validar_senha = dados
                    if validar_usuario == usuario and validar_senha == senha:
                        return True
    except FileNotFoundError:
        st.error("Arquivo não encontrado")
    return False
    
#Função criada para facilitar a criação de "cards" no site
def criar_conteudo(titulo, texto, imagem, nomelink, link):
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.subheader(titulo)
        st.write(texto)

        if nomelink and link:
            st.link_button(nomelink, link)

    with col2:
        st.image(imagem, use_container_width=True)

    st.divider()

#Tela de Login
if 'logado' not in st.session_state:
    st.session_state['logado'] = False
    
if not st.session_state['logado']:
    st.title('Login')
    usuario = st.text_input("Usuario")
    senha = st.text_input("Senha", type="password")

    if st.button("ENTRAR"):
        if login(usuario, senha):
            st.session_state['logado'] = True
            st.rerun()
        else:
            st.error("Usuário ou senha inválidos!")

else:
    #Título da página
    st.title("PROTEC+: PROTEÇÃO PARA IDOSOS")
    
    #Menus (Substituí as antigas abas)
    menu = st.sidebar.radio("PROTEC+", ["QUEM NÓS SOMOS", "GOLPES COMUNS", "CHATBOT"])
    
    #QUEM NÓS SOMOS
    if menu == "QUEM NÓS SOMOS":
         criar_conteudo(
            "Nosso Objetivo",
            """
            A tecnologia trouxe o mundo para a palma de nossas mãos, mas também abriu portas para pessoas mal-intencionadas. No Brasil, os golpes digitais já causam prejuízos de mais de R$ 1,1 bilhão por ano, e sabemos que os idosos são os alvos preferenciais.
    
            Para você, a perda de um golpe não é apenas financeira: é a quebra de confiança e a sensação de insegurança. Nosso portal nasceu para ser o seu "porto seguro" na internet.
    
            Os golpistas usam pressa e medo para enganar, mas nós estamos aqui para ensinar e ajudar você a identificar as armadilhas
            """,
            "idosos.jpg",
            "",
            "",
         )
    #GOLPES COMUNS
    elif menu == "GOLPES COMUNS":
    
        aba1, aba2, aba3, aba4 = st.tabs(["GOLPES NO WHATSAPP", "BANCO FALSO", "GOLPES DO PIX", "COMO SE PROTEGER?"])
    
        #Golpe zap zap
        with aba1:
            criar_conteudo(
                "Golpes no WhatsApp",
    
                """
                Criminosos usam a foto de uma pessoa para fingir ser ela. 
                
                Pedem dinheiro e criam urgência.
                """,
    
                "golpes-whatsapp.webp",
    
                "SAIBA MAIS",
    
                "https://www.gov.br/anatel/pt-br/assuntos/noticias/golpe-do-whatsapp-falso-veja-as-orientacoes-da-anatel-para-denunciar-e-se-proteger"
            )
        #Golpe Banco
        with aba2:
            criar_conteudo(
                "Golpe do Banco Falso",
    
                """
                Golpistas fingem ser bancos e pedem seus dados.
                """,
    
                "golpe_banco.jpg",
    
                "SAIBA MAIS",
    
                "https://g1.globo.com/rj/rio-de-janeiro/noticia/2026/04/02/golpistas-falso-bloqueio-cartao-roubar-dinheiro-vitimas.ghtml"
            )
        #Golpe Pix Falso
        with aba3:
            criar_conteudo(
                "Golpe do Pix",
    
                """
                Criminosos criam situações urgentes para convencer a vítima a transferir dinheiro rapidamente.
    
                Sempre confirme a situação com a pessoa antes de enviar qualquer valor.
                """,
    
                "golpe_pix.jpg",
    
                "SAIBA MAIS",
    
                "https://www.bcb.gov.br/meubc/faqs/p/vitima-fez-um-pix-e-caiu-em-um-golpe"
            )
    
    #Como se proteger?
        with aba4:
            criar_conteudo(
                "Como se Proteger?",
    
                """
                Não compartilhe códigos recebidos por SMS.
                Desconfie de mensagens urgentes.     
                Confirme pedidos de dinheiro por ligação.      
                Verifique links antes de clicar.     
                Peça ajuda a um familiar.     
                """,
    
                "seguranca-digital.jpg",
                "",
                "",
            )
    
    #ChatBot
    elif menu == "CHATBOT":
        st.subheader("Assistente Virtual PROTEC+")
        st.write("Estou aqui para tirar qualquer dúvida e ajudar a evitar golpes.")
    
        # Inicializa o cliente Groq
        client = Groq(api_key=st.secrets["GROQ_API_KEY"])
    
        if "messages" not in st.session_state:
            st.session_state.messages = []
    
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
        if prompt := st.chat_input("Diga o que recebeu..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
    
            with st.chat_message("assistant"):
                # Aqui usamos o modelo 'llama-3.3-70b-versatile', que é excelente e grátis
                chat_completion = client.chat.completions.create(
                    messages=[
                        {
                            "role": "system",
                            "content": "Você é um especialista em segurança digital para idosos. Seja gentil, use frases curtas e alerte se algo parecer golpe."
                        },
                        {
                            "role": "user",
                            "content": prompt,
                        }
                    ],
                model="llama-3.3-70b-versatile",
            )
            resposta = chat_completion.choices[0].message.content
            st.markdown(resposta)
            st.session_state.messages.append({"role": "assistant", "content": resposta})
