from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from database import criar_tabelas, get_connection

app = FastAPI()
criar_tabelas()

@app.get("/notas")
def listar_notas():
    con = get_connection()
    notas = con.execute("SELECT * FROM notas ORDER BY criada_em DESC").fetchall()
    con.close()
    return [dict(n) for n in notas]

@app.post("/notas")
def criar_nota(dados: dict):
    con = get_connection()
    con.execute(
        "INSERT INTO notas (titulo, conteudo) VALUES (?, ?)",
        (dados["titulo"], dados.get("conteudo", ""))
    )
    con.commit()
    con.close()
    return {"mensagem": "Nota criada!"}

@app.put("/notas/{id}")
def editar_nota(id: int, dados: dict):
    con = get_connection()
    con.execute(
        "UPDATE notas SET titulo=?, conteudo=? WHERE id=?",
        (dados["titulo"], dados.get("conteudo", ""), id)
    )
    con.commit()
    con.close()
    return {"mensagem": "Nota atualizada!"}

@app.patch("/notas/{id}/favoritar")
def favoritar_nota(id: int):
    con = get_connection()
    con.execute(
        "UPDATE notas SET favorita = CASE WHEN favorita=1 THEN 0 ELSE 1 END WHERE id=?",
        (id,)
    )
    con.commit()
    con.close()
    return {"mensagem": "Favorito atualizado!"}

@app.delete("/notas/{id}")
def deletar_nota(id: int):
    con = get_connection()
    con.execute("DELETE FROM notas WHERE id=?", (id,))
    con.commit()
    con.close()
    return {"mensagem": "Nota deletada!"}

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")