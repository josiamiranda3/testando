# 1) Criar a tabela de teste no SQL Server

# Cole e rode este SQL no Azure Data Studio (base SeuBanco). Ele cria dbo.Pacientes e insere linhas de teste:

# CREATE TABLE dbo.Pacientes (
#     paciente_id INT IDENTITY(1,1) PRIMARY KEY,
#     pac_nome VARCHAR(200),
#     status_orcamento VARCHAR(50),
#     autorizado_bd BIT,
#     email_alternativo VARCHAR(255)
# );

# INSERT INTO dbo.Pacientes (pac_nome, status_orcamento, autorizado_bd, email_alternativo)
# VALUES
# ('João Silva', 'Autorizado', 1, 'joao.teste@example.com'),
# ('Maria Souza', 'Pendente', 0, 'maria.teste@example.com'),
# ('Carlos Lima', 'Autorizado', 1, NULL);


# Teste: confirme no Azure Data Studio:

# SELECT * FROM dbo.Pacientes;


# Deve retornar 3 linhas.

# 2) Verificar drivers ODBC e testar conexão (script simples)

# Crie test_conn.py com este conteúdo, ajuste SERVER/DATABASE/USER/PASS e execute. Ele mostra drivers disponíveis e testa uma query simples.

# import pyodbc

# # ajuste aqui
# DRIVER = "ODBC Driver 18 for SQL Server"  # verifique exatamente o nome no Painel ODBC
# SERVER = "seu-servidor.database.windows.net,1433"
# DATABASE = "SeuBanco"
# USERNAME = "seu_usuario"
# PASSWORD = "sua_senha"

# print("ODBC drivers disponíveis:", pyodbc.drivers())

# conn_str = (
#     f"DRIVER={{{DRIVER}}};SERVER={SERVER};DATABASE={DATABASE};"
#     f"UID={USERNAME};PWD={PASSWORD};Encrypt=yes;TrustServerCertificate=no;"
# )

# try:
#     with pyodbc.connect(conn_str, timeout=5) as conn:
#         print("Conectado com sucesso!")
#         cur = conn.cursor()
#         cur.execute("SELECT TOP 1 1 AS teste")
#         print(cur.fetchone())
# except Exception as e:
#     print("Falha ao conectar:", e)


# Se der erro: verifique nome do driver em pyodbc.drivers() e credenciais/porta/firewall.

# 3) Ler os pacientes autorizados com Pandas

# Arquivo ler_pacientes.py — ele busca só pacientes com status_orcamento = 'Autorizado' e autorizado_bd = 1.

# import pyodbc
# import pandas as pd

# DRIVER = "ODBC Driver 18 for SQL Server"
# SERVER = "seu-servidor.database.windows.net,1433"
# DATABASE = "SeuBanco"
# USERNAME = "seu_usuario"
# PASSWORD = "sua_senha"

# conn_str = (
#     f"DRIVER={{{DRIVER}}};SERVER={SERVER};DATABASE={DATABASE};"
#     f"UID={USERNAME};PWD={PASSWORD};Encrypt=yes;TrustServerCertificate=no;"
# )

# sql = """
# SELECT paciente_id, pac_nome, status_orcamento, autorizado_bd, email_alternativo
# FROM dbo.Pacientes
# WHERE status_orcamento = 'Autorizado' AND autorizado_bd = 1
# """

# with pyodbc.connect(conn_str) as conn:
#     df = pd.read_sql(sql, conn)

# print("Linhas retornadas:", len(df))
# print(df.head())


# Teste: Rode python ler_pacientes.py. Deve imprimir os pacientes autorizados (no nosso exemplo: João e Carlos).

# 4) Gerar uma planilha por paciente (teste local)

# Arquivo gerar_planilha.py — lê um DataFrame (pode reutilizar o df do passo anterior) e salva planilhas locais.

# import pandas as pd

# # simule df com uma linha (ou importe do passo 3)
# df = pd.DataFrame([
#     {"paciente_id": 1, "pac_nome": "João Silva", "status_orcamento": "Autorizado", "autorizado_bd": 1, "email_alternativo": "joao.teste@example.com"}
# ])

# for _, row in df.iterrows():
#     paciente_id = row["paciente_id"]
#     planilha = f"paciente_{paciente_id}.xlsx"
#     pd.DataFrame([row]).to_excel(planilha, index=False)
#     print("Planilha criada:", planilha)


# Teste: Rode python gerar_planilha.py e verifique o arquivo gerado no diretório.

# 5) Teste de envio de e-mail (modo seguro: servidor SMTP de depuração local)

# Antes de usar Gmail/real, teste com servidor local que só mostra o e-mail no console.

# Abra um terminal e rode:

# python -m smtpd -n -c DebuggingServer localhost:1025


# (Em outra janela/terminal execute o Python que envia o e-mail.)

# Código de envio de teste (envia_teste_local.py):

# import smtplib
# from email.message import EmailMessage

# SMTP_HOST = "localhost"
# SMTP_PORT = 1025
# SMTP_USER = ""   # não necessário para o server de depuração
# SMTP_PASS = ""

# msg = EmailMessage()
# msg["From"] = "remetente@teste.com"
# msg["To"] = "destino@teste.com"
# msg["Subject"] = "Teste envio local"
# msg.set_content("Corpo do e-mail de teste.")

# # anexo opcional
# msg.add_attachment(b"conteudo", maintype="application", subtype="octet-stream", filename="teste.txt")

# with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
#     # sem starttls neste servidor de depuração
#     server.send_message(msg)

# print("E-mail (simulado) enviado — ver console do servidor smtpd.")


# Ver: o terminal que executou o smtpd exibirá o conteúdo do e-mail. Isso garante que a lógica de criar e enviar mensagem está funcionando.

# 6) Teste de envio real (Gmail) — com senha de aplicativo

# Se quiser enviar com Gmail real, faça:

# Gere senha de aplicativo em: Conta Google → Segurança → Senhas de app. Use essa senha (não sua senha normal).

# Altere o código para usar smtp.gmail.com:587, faça starttls() e login(SMTP_USER, SMTP_PASS).

# Exemplo (use só depois de testar localmente):

# import smtplib
# from email.message import EmailMessage

# SMTP_HOST = "smtp.gmail.com"
# SMTP_PORT = 587
# SMTP_USER = "seu.email@gmail.com"
# SMTP_PASS = "SENHA_DE_APP_AQUI"

# msg = EmailMessage()
# msg["From"] = SMTP_USER
# msg["To"] = "destino@exemplo.com"
# msg["Subject"] = "Teste Gmail"
# msg.set_content("Teste Gmail via senha de app.")

# with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
#     server.starttls()
#     server.login(SMTP_USER, SMTP_PASS)
#     server.send_message(msg)

# print("E-mail enviado (Gmail).")


# Atenção: use senha de app do Gmail, caso contrário o Gmail bloqueia.

# 7) Script final enxuto (dry-run / envio)

# Quando todos os passos acima estiverem OK, use este script completo (salve como pipeline_simples.py). Ele lê o banco, gera planilhas, faz dry-run por padrão; use --send para enviar de verdade. Ele também usa .env (opcional) — veja instrução abaixo.

# #!/usr/bin/env python3
# import os
# import argparse
# import pyodbc
# import pandas as pd
# import smtplib
# from email.message import EmailMessage
# from dotenv import load_dotenv

# load_dotenv()  # carrega .env se existir

# # configs (pega do env ou usa valor literal)
# DRIVER = os.getenv("ODBC_DRIVER", "ODBC Driver 18 for SQL Server")
# SERVER = os.getenv("DB_SERVER", "seu-servidor.database.windows.net,1433")
# DATABASE = os.getenv("DB_NAME", "SeuBanco")
# USERNAME = os.getenv("DB_USER", "seu_usuario")
# PASSWORD = os.getenv("DB_PASS", "sua_senha")

# SMTP_HOST = os.getenv("SMTP_HOST", "localhost")
# SMTP_PORT = int(os.getenv("SMTP_PORT", "1025"))
# SMTP_USER = os.getenv("SMTP_USER", "")
# SMTP_PASS = os.getenv("SMTP_PASS", "")
# EMAIL_FALLBACK = os.getenv("EMAIL_FALLBACK", "")

# def get_conn():
#     conn_str = (
#         f"DRIVER={{{DRIVER}}};SERVER={SERVER};DATABASE={DATABASE};"
#         f"UID={USERNAME};PWD={PASSWORD};Encrypt=yes;TrustServerCertificate=no;"
#     )
#     return pyodbc.connect(conn_str)

# def fetch_pacientes(conn):
#     sql = """
#     SELECT paciente_id, pac_nome, status_orcamento, autorizado_bd, email_alternativo
#     FROM dbo.Pacientes
#     WHERE status_orcamento = 'Autorizado' AND autorizado_bd = 1
#     """
#     return pd.read_sql(sql, conn)

# def make_email(from_addr, to_addr, subject, body, attachment_path=None):
#     msg = EmailMessage()
#     msg["From"] = from_addr
#     msg["To"] = to_addr
#     msg["Subject"] = subject
#     msg.set_content(body)
#     if attachment_path:
#         with open(attachment_path, "rb") as f:
#             msg.add_attachment(f.read(), maintype="application", subtype="octet-stream", filename=os.path.basename(attachment_path))
#     return msg

# def send_email(msg):
#     with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
#         if SMTP_HOST != "localhost":
#             server.starttls()
#             server.login(SMTP_USER, SMTP_PASS)
#         server.send_message(msg)

# def main(send=False):
#     with get_conn() as conn:
#         df = fetch_pacientes(conn)

#     if df.empty:
#         print("Nenhum paciente autorizado encontrado.")
#         return

#     for _, row in df.iterrows():
#         pid = row["paciente_id"]
#         nome = row["pac_nome"]
#         email_destino = row["email_alternativo"] or EMAIL_FALLBACK
#         if not email_destino:
#             print(f"[PULAR] paciente {pid} sem email destino.")
#             continue

#         planilha = f"paciente_{pid}.xlsx"
#         pd.DataFrame([row]).to_excel(planilha, index=False)
#         subject = f"Dados do paciente {nome} (ID {pid})"
#         body = f"Segue em anexo os dados do paciente {nome} (ID {pid})."

#         msg = make_email(SMTP_USER or "remetente@teste.com", email_destino, subject, body, planilha)

#         if send:
#             try:
#                 send_email(msg)
#                 print(f"[ENVIADO] {email_destino} (paciente {pid})")
#             except Exception as e:
#                 print(f"[ERRO] falha ao enviar para {email_destino}: {e}")
#         else:
#             print(f"[DRY-RUN] Preparado envio para {email_destino} com anexo {planilha}")

# if __name__ == "__main__":
#     import sys
#     send_flag = "--send" in sys.argv
#     main(send=send_flag)


# Como usar

# Teste local (sem enviar):
# python pipeline_simples.py

# Enviar de verdade (após configurar SMTP com Gmail senha de app):
# python pipeline_simples.py --send

# .env recomendada (arquivo .env no mesmo diretório):

# ODBC_DRIVER=ODBC Driver 18 for SQL Server
# DB_SERVER=seu-servidor.database.windows.net,1433
# DB_NAME=SeuBanco
# DB_USER=seu_usuario
# DB_PASS=sua_senha
# SMTP_HOST=localhost
# SMTP_PORT=1025
# SMTP_USER=
# SMTP_PASS=
# EMAIL_FALLBACK=meu.fallback@exemplo.com


# Mude SMTP_HOST/SMTP_PORT para smtp.gmail.com/587 e preencha SMTP_USER/SMTP_PASS (senha de app) quando for enviar de verdade.

# Dicas rápidas de troubleshooting

# Erro de driver: verifique pyodbc.drivers() e use exatamente o nome.

# Timeout/conexão recusada: verifique firewall e porta 1433 no servidor SQL.

# Gmail: 535 Authentication → provavelmente precisa senha de app ou ativar configuração de segurança.

# Row com email NULL → script pula, a menos que você defina EMAIL_FALLBACK.

# Permissões SQL: usuário deve ter SELECT na tabela criada.
