# # mesmo exemplo básico do Zimbra

# # ---------------- BIBLIOTECAS ----------------
# import smtplib  # Biblioteca para enviar e-mails via SMTP
# from email.message import EmailMessage  # Para criar mensagens de e-mail

# # ---------------- CONFIGURAÇÕES ----------------
# SMTP_HOST = "smtp.seudominio.com"       # Servidor SMTP do Zimbra
# SMTP_PORT = 587                          # Porta do SMTP (587 é padrão para TLS)
# SMTP_USER = "seuusuario@seudominio.com" # Usuário/login do Zimbra
# SMTP_PASS = "sua_senha"                  # Senha do e-mail

# # ---------------- PASSO 1: MONTAR E-MAIL ----------------
# # Cria objeto de e-mail
# msg = EmailMessage()

# # Define remetente
# msg["From"] = SMTP_USER

# # Define destinatário
# msg["To"] = "destino@dominio.com"  # Troque pelo e-mail de quem vai receber

# # Define assunto do e-mail
# msg["Subject"] = "Teste Zimbra"

# # Define o corpo da mensagem
# msg.set_content("Este é um teste de envio via Zimbra.")

# # ---------------- PASSO 2: ENVIO DO E-MAIL ----------------
# # Conecta ao servidor SMTP
# with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
#     server.starttls()                # Habilita criptografia TLS
#     server.login(SMTP_USER, SMTP_PASS)  # Faz login no servidor
#     server.send_message(msg)            # Envia a mensagem

# # ---------------- PASSO 3: CONFIRMAÇÃO ----------------
# print("E-mail enviado com sucesso via Zimbra!")
