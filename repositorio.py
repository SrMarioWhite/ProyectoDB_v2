async def obtener_libros_por_autor(autor_id: int):
    query = """
        SELECT l.libro_id, l.titulo, l.fecha_publicacion
        FROM libros l
        JOIN "Autores_Libros" al ON l.libro_id = al.libro_id
        WHERE al.autor_id = $1;
    """
    async with pool.acquire() as connection:
        filas = await connection.fetch(query, autor_id)
        return [dict(fila) for fila in filas]

async def obtener_autores(conn) -> list[dict]:
    rows = await conn.fetch(
        "SELECT * FROM autores ORDER BY id"
    )

    return [dict(row) for row in rows]


async def obtener_autor(
    conn,
    autor_id: int
) -> dict | None:

    row = await conn.fetchrow(
        "SELECT * FROM autores WHERE id = $1",
        autor_id
    )

    return dict(row) if row else None


async def crear_autor(
    conn,
    nombre: str,
    pais: str | None,
    nacimiento: int | None
) -> dict:

    row = await conn.fetchrow(
        """
        INSERT INTO autores (nombre, pais, nacimiento)
        VALUES ($1, $2, $3)
        RETURNING *
        """,
        nombre,
        pais,
        nacimiento,
    )

    return dict(row)


async def actualizar_autor(
    conn,
    autor_id: int,
    nombre: str,
    pais: str | None,
    nacimiento: int | None
) -> dict | None:

    row = await conn.fetchrow(
        """
        UPDATE autores
        SET nombre = $1,
            pais = $2,
            nacimiento = $3
        WHERE id = $4
        RETURNING *
        """,
        nombre,
        pais,
        nacimiento,
        autor_id,
    )

    return dict(row) if row else None


async def eliminar_autor(
    conn,
    autor_id: int
) -> bool:

    result = await conn.execute(
        "DELETE FROM autores WHERE id = $1",
        autor_id
    )

    return result == "DELETE 1"