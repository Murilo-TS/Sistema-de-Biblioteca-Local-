from conexao import Conexao

class LivroCRUD:
    def __init__(self):
        self.db = Conexao()

    #método para inserir dados no BD
    def inserir(self, nome, autor, paginas, data_pub):
        conexao = self.db.conectar()
        if conexao:
            try:
                cursor = conexao.cursor()
                sql = """INSERT INTO LIVROS 
                        (NMLIVROS, AUTORES, QTD_PAGINAS, DATA_DE_PUBLICAO) 
                        VALUES (%s, %s, %s, %s)"""
                valores = (nome, autor, paginas, data_pub)
                cursor.execute(sql, valores)
                conexao.commit()
                cursor.close()
                self.db.desconectar()
            except:
                print("ERRO, algo de errado ao tentar inserir no BD!")

    # Método de pegar os dados no banco e colocalos em uma lista
    def listar(self):
        conexao = self.db.conectar()
        livros = []
        if conexao:
            cursor = conexao.cursor()
            cursor.execute("SELECT * FROM LIVROS")
            livros = cursor.fetchall()
            cursor.close()
            self.db.desconectar()
        return livros

    #método para atualizar os dados no BD
    def atualizar(self, idlivro, nome, autor, paginas, data_pub):
        conexao = self.db.conectar()
        if conexao:
            try:
                cursor = conexao.cursor()
                sql = """UPDATE LIVROS 
                        SET NMLIVROS=%s, AUTORES=%s, QTD_PAGINAS=%s, DATA_DE_PUBLICAO=%s 
                        WHERE IDLIVRO=%s"""
                valores = (nome, autor, paginas, data_pub, idlivro)
                cursor.execute(sql, valores)
                conexao.commit()
                cursor.close()
                self.db.desconectar()
            except:
                print("ERRO, algo de errado ao atualizar no BD")

    #método para deletar dado no BD
    def deletar(self, idlivro):
        conexao = self.db.conectar()
        if conexao:
            try:
                cursor = conexao.cursor()
                sql = "DELETE FROM LIVROS WHERE IDLIVRO=%s"
                cursor.execute(sql, (idlivro,))
                conexao.commit()
                cursor.close()
                self.db.desconectar()
            except:
                print("ERRO, algo de errado ao tentar deletar dados no BD")