import mysql.connector

class Conexao:
    def __init__(self):
        self.conexao = None

    # Conecta o sistema ao BD para executar mmd e mml, ou, os CRUDs
    def conectar(self):
        try:
            self.conexao = mysql.connector.connect(
                host="localhost",   #servidor local, no caso, na máquina
                user="root",          # user padrão
                password="adM12#",    # senha
                database="biblioteca",  #nome do banco de dados
                port=3300             # trocar se estiver usando outra porta
            )
            return self.conexao
        except mysql.connector.Error as erro:
            print("Erro ao conectar ao banco:", erro)
            return None

    #método para desconectar do BD
    def desconectar(self):
        if self.conexao and self.conexao.is_connected():
            self.conexao.close()
