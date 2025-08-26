# Planilha

#  Loop pelos pacientes
# for _, row in df.iterrows():


# df.iterrows() percorre todas as linhas do DataFrame (df) retornado pela consulta SQL.

# Cada linha representa um paciente.

#  Definindo o nome do arquivo
# paciente_id = row["paciente_id"]
# planilha = f"paciente_{paciente_id}.xlsx"


# O nome do arquivo será, por exemplo, paciente_123.xlsx.

# Assim, cada paciente terá sua própria planilha.

#  Criando a planilha
# pd.DataFrame([row]).to_excel(planilha, index=False)


# [row] cria uma lista com a linha do DataFrame.

# pd.DataFrame([row]) transforma essa linha em um novo DataFrame, pronto para exportar.

# .to_excel(planilha, index=False) salva o arquivo Excel, sem a coluna de índice.

#  Mensagem de confirmação
# print(f"Planilha criada: {planilha}")


# Mostra no console que a planilha foi criada com sucesso.

#  Resultado:
# Para cada paciente no DataFrame, será criado um arquivo Excel individual com os dados do paciente.


##################################################################################################


# # ideia inicial um pacitente por vez

# Filtrando antes do loop
# # Supondo que você quer o paciente com ID = 123
# paciente_id_especifico = 123
# df_paciente = df[df["paciente_id"] == paciente_id_especifico]

# # Cria a planilha
# for _, row in df_paciente.iterrows():
#     planilha = f"paciente_{row['paciente_id']}.xlsx"
#     pd.DataFrame([row]).to_excel(planilha, index=False)
#     print(f"Planilha criada: {planilha}")

#  Aqui o loop vai percorrer apenas o paciente com ID 123.

# Adicionando condição dentro do loop
# paciente_id_especifico = 123

# for _, row in df.iterrows():
#     if row["paciente_id"] == paciente_id_especifico:
#         planilha = f"paciente_{row['paciente_id']}.xlsx"
#         pd.DataFrame([row]).to_excel(planilha, index=False)
#         print(f"Planilha criada: {planilha}")

# Aqui você percorre todos, mas só gera a planilha quando a condição é verdadeira.
