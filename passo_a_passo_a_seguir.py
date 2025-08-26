# O Azure SQL Database exige um driver ODBC para comunicação com o Python.

# Instalar o driver ODBC no Windows

# Para se conectar ao SQL Server/Azure SQL, você precisa do ODBC Driver 18 para SQL Server.

# Passos:

# Acesse o site oficial da Microsoft:
# ODBC Driver 18 for SQL Server

# Baixe o instalador para Windows (x64 para 64 bits ou x86 para 32 bits).

# Execute o instalador e siga as instruções padrão.

# Após instalar, você pode verificar se o driver está disponível:

# Abra o Prompt de Comando ou PowerShell e digite:

# py -m pip install pyodbc pandas


# E teste com este script para ver os drivers disponíveis:

# import pyodbc

# print("Drivers ODBC disponíveis:")
# for d in pyodbc.drivers():
#     print(" -", d)


# Verifique se aparece ODBC Driver 18 for SQL Server.


# Bibliotecas Python necessárias

# # Você precisará das seguintes bibliotecas Python:

# pyodbc

# Para conectar e consultar o SQL Server/Azure SQL via ODBC.

# Instalação:

# pip install pyodbc


# pandas

# Para manipular os dados retornados do banco e criar planilhas Excel.

# Instalação:

# pip install pandas

#  smtplib

# Biblioteca nativa do Python, não precisa instalar.

# Usada para enviar e-mails via SMTP.

#  email (EmailMessage)

# Também é nativa do Python.

# Serve para montar os e-mails e anexar arquivos.


# ----------------------------------------------------------------------------


# Passo 1 – Verificar drivers ODBC

# Antes de tentar conectar, é fundamental garantir que o driver para SQL Server está instalado. Crie um arquivo check_odbc.py:

# import pyodbc

# print("Drivers ODBC disponíveis:")
# for d in pyodbc.drivers():
#     print(" -", d)


# Como testar:

# python check_odbc.py


# Confirme que aparece algo como: ODBC Driver 18 for SQL Server.

# Passo 2 – Testar conexão com o banco

# Crie um arquivo test_connection.py para verificar se consegue se conectar ao Azure SQL:

# import pyodbc

# SERVER   = "seu-servidor.database.windows.net"
# DATABASE = "SeuBanco"
# USERNAME = "seu_usuario"
# PASSWORD = "sua_senha"

# conn_str = (
#     f"DRIVER={{ODBC Driver 18 for SQL Server}};"
#     f"SERVER={SERVER};DATABASE={DATABASE};"
#     f"UID={USERNAME};PWD={PASSWORD};Encrypt=yes;TrustServerCertificate=no;"
# )

# try:
#     conn = pyodbc.connect(conn_str)
#     print(" Conexão bem-sucedida!")
#     conn.close()
# except Exception as e:
#     print(" Falha na conexão:", e)


# Rode:

# python test_connection.py

# Passo 3 – Consultar os dados

# Agora você testa a query e visualiza os registros retornados:

# import pyodbc
# import pandas as pd

# SERVER   = "seu-servidor.database.windows.net"
# DATABASE = "SeuBanco"
# USERNAME = "seu_usuario"
# PASSWORD = "sua_senha"

# conn_str = (
#     f"DRIVER={{ODBC Driver 18 for SQL Server}};"
#     f"SERVER={SERVER};DATABASE={DATABASE};"
#     f"UID={USERNAME};PWD={PASSWORD};Encrypt=yes;TrustServerCertificate=no;"
# )

# conn = pyodbc.connect(conn_str)

# sql = """
# SELECT paciente_id, pac_nome, status_orcamento, autorizado_bd, email_alternativo
# FROM dbo.Pacientes
# WHERE status_orcamento = 'Autorizado' AND autorizado_bd = 1
# """

# df = pd.read_sql(sql, conn)
# conn.close()

# if df.empty:
#     print("Nenhum paciente encontrado.")
# else:
#     print(f"{len(df)} pacientes encontrados:")
#     print(df.head())


#  Verifique que os dados retornam corretamente.

# Passo 4 – Criar planilhas Excel por paciente

# Agora, você cria os arquivos Excel para cada paciente:

# import pandas as pd

# EMAIL_FALLBACK = None  # Caso não tenha email

# for _, row in df.iterrows():
#     paciente_id = row["paciente_id"]
#     planilha = f"paciente_{paciente_id}.xlsx"
#     pd.DataFrame([row]).to_excel(planilha, index=False)
#     print(f"Planilha criada: {planilha}")


#  Abra um dos arquivos gerados para confirmar que os dados estão corretos.

# Passo 5 – Montar e verificar e-mail (sem enviar ainda)

# Aqui você testa a criação do e-mail e o anexo, mas não envia:

# from email.message import EmailMessage

# SMTP_USER = "jmolima2003@gmail.com"

# for _, row in df.iterrows():
#     paciente_id = row["paciente_id"]
#     nome = row["pac_nome"]
#     email_destino = row["email_alternativo"] or EMAIL_FALLBACK

#     planilha = f"paciente_{paciente_id}.xlsx"

#     msg = EmailMessage()
#     msg["From"] = SMTP_USER
#     msg["To"] = email_destino
#     msg["Subject"] = f"Dados do paciente {nome} (ID {paciente_id})"
#     msg.set_content(f"Segue em anexo os dados do paciente {nome} (ID {paciente_id}).")

#     with open(planilha, "rb") as f:
#         msg.add_attachment(f.read(), maintype="application", subtype="octet-stream", filename=planilha)

#     print(f"E-mail pronto para: {email_destino}, assunto: {msg['Subject']}")


#  Aqui você apenas verifica a montagem do e-mail e se os anexos foram adicionados.

# Passo 6 – Enviar e-mail real

# Quando tudo estiver funcionando, você pode enviar os e-mails:

# import smtplib

# SMTP_HOST = "smtp.gmail.com"
# SMTP_PORT = 587
# SMTP_USER = "jmolima2003@gmail.com"
# SMTP_PASS = "SUA_SENHA_DE_APP"  # Use senha de app do Gmail

# for _, row in df.iterrows():
#     paciente_id = row["paciente_id"]
#     nome = row["pac_nome"]
#     email_destino = row["email_alternativo"] or EMAIL_FALLBACK
#     planilha = f"paciente_{paciente_id}.xlsx"

#     msg = EmailMessage()
#     msg["From"] = SMTP_USER
#     msg["To"] = email_destino
#     msg["Subject"] = f"Dados do paciente {nome} (ID {paciente_id})"
#     msg.set_content(f"Segue em anexo os dados do paciente {nome} (ID {paciente_id}).")

#     with open(planilha, "rb") as f:
#         msg.add_attachment(f.read(), maintype="application", subtype="octet-stream", filename=planilha)

#     with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
#         server.starttls()
#         server.login(SMTP_USER, SMTP_PASS)
#         server.send_message(msg)

#     print(f"E-mail enviado para {email_destino} (paciente {nome})")


# 3

# # Importações necessárias
# import pyodbc      # Para conectar ao SQL Server
# import pandas as pd # Para manipular dados e criar Excel
# import smtplib      # Para enviar e-mails
# from email.message import EmailMessage  # Para montar os e-mails

# # ---------------- CONFIGURAÇÕES ----------------
# # Banco de dados (Azure SQL)
# SERVER   = "seu-servidor.database.windows.net"  # Substitua pelo seu servidor
# DATABASE = "SeuBanco"                            # Substitua pelo nome do banco
# USERNAME = "seu_usuario"                         # Seu usuário do banco
# PASSWORD = "sua_senha"                           # Sua senha do banco

# # E-mail (exemplo: Gmail / Outlook)
# SMTP_HOST = "smtp.gmail.com"   # Servidor SMTP do Gmail
# SMTP_PORT = 587                # Porta TLS
# SMTP_USER = "seu_email@gmail.com"
# SMTP_PASS = "SUA_SENHA_DE_APP"  # Gmail exige senha de app
# EMAIL_FALLBACK = None           # Caso não haja email do paciente

# # ---------------- PASSO 1: Testar conexão ----------------
# try:
#     # String de conexão ODBC
#     conn_str = (
#         f"DRIVER={{ODBC Driver 18 for SQL Server}};"
#         f"SERVER={SERVER};DATABASE={DATABASE};"
#         f"UID={USERNAME};PWD={PASSWORD};Encrypt=yes;TrustServerCertificate=no;"
#     )
#     conn = pyodbc.connect(conn_str)
#     print(" Conexão com o banco de dados estabelecida com sucesso!")
# except Exception as e:
#     print(" Erro ao conectar ao banco:", e)
#     exit()

# # ---------------- PASSO 2: Consultar dados ----------------
# # Ajuste a query conforme sua tabela e colunas
# sql = """
# SELECT paciente_id, pac_nome, status_orcamento, autorizado_bd, email_alternativo
# FROM dbo.Pacientes
# WHERE status_orcamento = 'Autorizado' AND autorizado_bd = 1
# """

# # Lê os dados em um DataFrame pandas
# df = pd.read_sql(sql, conn)
# conn.close()  # Fecha a conexão

# # Verifica se há pacientes
# if df.empty:
#     print("Nenhum paciente encontrado.")
#     exit()
# else:
#     print(f"{len(df)} pacientes encontrados.")
#     print(df.head())  # Mostra os primeiros registros

# # ---------------- PASSO 3: Criar planilhas Excel ----------------
# for _, row in df.iterrows():
#     paciente_id = row["paciente_id"]
#     planilha = f"paciente_{paciente_id}.xlsx"

#     # Cria arquivo Excel com os dados do paciente
#     pd.DataFrame([row]).to_excel(planilha, index=False)
#     print(f" Planilha criada: {planilha}")

# # ---------------- PASSO 4: Montar e enviar e-mails ----------------
# for _, row in df.iterrows():
#     paciente_id = row["paciente_id"]
#     nome = row["pac_nome"]
#     email_destino = row["email_alternativo"] or EMAIL_FALLBACK
#     planilha = f"paciente_{paciente_id}.xlsx"

#     # Monta o e-mail
#     msg = EmailMessage()
#     msg["From"] = SMTP_USER
#     msg["To"] = email_destino
#     msg["Subject"] = f"Dados do paciente {nome} (ID {paciente_id})"
#     msg.set_content(f"Segue em anexo os dados do paciente {nome} (ID {paciente_id}).")

#     # Anexa a planilha
#     with open(planilha, "rb") as f:
#         msg.add_attachment(f.read(),
#                            maintype="application",
#                            subtype="octet-stream",
#                            filename=planilha)

#     # Envia o e-mail
#     try:
#         with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
#             server.starttls()
#             server.login(SMTP_USER, SMTP_PASS)
#             server.send_message(msg)
#         print(f" E-mail enviado para {email_destino} (paciente {nome})")
#     except Exception as e:
#         print(f" Falha ao enviar e-mail para {email_destino}: {e}")
# # ---------------- FIM ----------------
