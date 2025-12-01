import sqlite3

con = sqlite3.connect("escola.db")
cur = con.cursor()

try:
    cur.execute("ALTER TABLE alunos ADD COLUMN id_turma INTEGER;")
    print("✔ Coluna id_turma adicionada com sucesso!")
except Exception as e:
    print("⚠ Erro (talvez a coluna já exista):", e)

con.commit()
con.close()
