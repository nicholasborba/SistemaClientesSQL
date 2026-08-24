from banco import conectar


def cadastrar_cliente(nome, email, telefone):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO clientes (nome, email, telefone)
        VALUES (?, ?, ?)
    """, (nome, email, telefone))

    conexao.commit()
    conexao.close()


def listar_clientes():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, nome, email, telefone
        FROM clientes
        ORDER BY id
    """)

    clientes = cursor.fetchall()

    conexao.close()

    return clientes


def buscar_cliente(nome):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, nome, email, telefone
        FROM clientes
        WHERE nome LIKE ?
        ORDER BY nome
    """, (f"%{nome}%",))

    clientes = cursor.fetchall()

    conexao.close()

    return clientes


def buscar_cliente_por_id(cliente_id):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, nome, email, telefone
        FROM clientes
        WHERE id = ?
    """, (cliente_id,))

    cliente = cursor.fetchone()

    conexao.close()

    return cliente


def atualizar_cliente(cliente_id, nome, email, telefone):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE clientes
        SET nome = ?, email = ?, telefone = ?
        WHERE id = ?
    """, (nome, email, telefone, cliente_id))

    conexao.commit()

    atualizado = cursor.rowcount > 0

    conexao.close()

    return atualizado


def remover_cliente(cliente_id):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        DELETE FROM clientes
        WHERE id = ?
    """, (cliente_id,))

    conexao.commit()

    removido = cursor.rowcount > 0

    conexao.close()

    return removido