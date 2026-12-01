"""
UC01 Sem04 — Kelvin (Trilha B: Vetorização & Carga) — CVM
Geração de embeddings (BAAI/bge-m3, 1024 dimensões) e persistência no pgvector.
"""

from __future__ import annotations

import json

import ollama

DIMENSAO_ESPERADA = 1024
MODELO_EMBEDDING_PADRAO = "bge-m3"


def gerar_embedding(
    texto: str,
    modelo: str = MODELO_EMBEDDING_PADRAO,
    host: str | None = None,
) -> list[float]:
    """Gera vetor de embedding via Ollama (bge-m3) e valida 1024 dimensões."""
    if not texto or not texto.strip():
        raise ValueError("Texto vazio não pode ser vetorizado.")

    if host:
        resposta = ollama.Client(host=host).embeddings(model=modelo, prompt=texto)
    else:
        resposta = ollama.embeddings(model=modelo, prompt=texto)
    vetor = (
        resposta["embedding"]
        if isinstance(resposta, dict)
        else resposta.embedding
    )
    if len(vetor) != DIMENSAO_ESPERADA:
        raise ValueError(
            f"Dimensão inesperada para {modelo}: esperado {DIMENSAO_ESPERADA}, "
            f"obtido {len(vetor)}."
        )
    return [float(x) for x in vetor]


def persistir_chunk(
    conn,
    documento_id: int,
    hierarquia_normativa: str,
    texto_chunk: str,
    embedding: list[float],
) -> int:
    """Insere um chunk vetorizado na tabela chunks_regulatorios e retorna o id."""
    if len(embedding) != DIMENSAO_ESPERADA:
        raise ValueError(
            f"Embedding deve ter {DIMENSAO_ESPERADA} dimensões, recebeu {len(embedding)}."
        )

    sql = """
        INSERT INTO chunks_regulatorios (
            documento_id, hierarquia_normativa, texto_chunk, embedding
        )
        VALUES (%s, %s, %s, %s::vector)
        RETURNING id;
    """
    vetor_literal = json.dumps(embedding)
    with conn.cursor() as cur:
        cur.execute(
            sql,
            (documento_id, hierarquia_normativa, texto_chunk, vetor_literal),
        )
        row = cur.fetchone()
    conn.commit()
    return int(row[0])


def buscar_chunks_similares(
    conn,
    consulta_embedding: list[float],
    limite: int = 5,
) -> list[tuple]:
    """Executa busca vetorial por similaridade de cosseno (operador <=>) no pgvector."""
    sql = """
        SELECT
            c.id,
            d.numero_norma,
            c.hierarquia_normativa,
            c.texto_chunk,
            1 - (c.embedding <=> %s::vector) AS similaridade
        FROM chunks_regulatorios c
        JOIN documentos_regulatorios d ON d.id = c.documento_id
        ORDER BY c.embedding <=> %s::vector
        LIMIT %s;
    """
    vetor_literal = json.dumps(consulta_embedding)
    with conn.cursor() as cur:
        cur.execute(sql, (vetor_literal, vetor_literal, limite))
        return cur.fetchall()


def buscar_chunks_hibrido(
    conn,
    consulta_texto: str,
    consulta_embedding: list[float],
    limite: int = 5,
    numero_norma_filtro: str | None = None,
) -> list[tuple]:
    """
    Busca híbrida combinando similaridade vetorial (pgvector <=>) e busca lexical
    (tsvector/GIN em português com f_unaccent), com filtro opcional por número da norma.
    """
    sql = """
        WITH pontuados AS (
            SELECT
                c.id,
                d.numero_norma,
                c.hierarquia_normativa,
                c.texto_chunk,
                (1 - (c.embedding <=> %s::vector)) AS sim_vetorial,
                COALESCE(
                    ts_rank_cd(
                        c.tsv_lexical,
                        plainto_tsquery('portuguese', f_unaccent(%s))
                    ),
                    0.0
                ) AS score_lexical
            FROM chunks_regulatorios c
            JOIN documentos_regulatorios d ON d.id = c.documento_id
            WHERE (
                %s::text IS NULL
                OR d.numero_norma ~* %s
                OR d.caminho_arquivo ~* %s
            )
        )
        SELECT
            id,
            numero_norma,
            hierarquia_normativa,
            texto_chunk,
            (0.75 * sim_vetorial + 0.25 * LEAST(score_lexical, 1.0)) AS score_hibrido
        FROM pontuados
        ORDER BY score_hibrido DESC
        LIMIT %s;
    """
    vetor_literal = json.dumps(consulta_embedding)
    if numero_norma_filtro:
        padrao_num = rf"(^|\D)0*{int(numero_norma_filtro)}(\D|$)"
    else:
        padrao_num = None
    with conn.cursor() as cur:
        cur.execute(
            sql,
            (
                vetor_literal,
                consulta_texto,
                padrao_num,
                padrao_num,
                padrao_num,
                limite,
            ),
        )
        return cur.fetchall()
