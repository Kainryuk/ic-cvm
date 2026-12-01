"""
UC01 Sem04 — Fatiador estrutural de textos normativos da CVM (compatível com Trilha A).
Divide normas da CVM preservando a hierarquia (Capítulo, Seção, Artigo, Parágrafo).
"""

from __future__ import annotations

import re

_RE_CAPITULO = re.compile(
    r"^(CAP[ÍI]TULO\s+[IVXLCDM0-9]+(?:\s*[–-]\s*.*)?)$",
    re.IGNORECASE,
)
_RE_SECAO = re.compile(
    r"^(Se[çc][ãa]o\s+[IVXLCDM0-9]+(?:\s*[–-]\s*.*)?)$",
    re.IGNORECASE,
)
_RE_ARTIGO = re.compile(
    r"^(Art\.\s*\d+[º°o]?(?:-[A-Z])?)\b",
    re.IGNORECASE,
)
_RE_PARAGRAFO = re.compile(
    r"^(§\s*\d+[º°o]?|Par[áa]grafo\s+[úu]nico)\b",
    re.IGNORECASE,
)


def _quebrar_por_tamanho(texto: str, max_chars: int) -> list[str]:
    """Divide um bloco longo em sub-blocos respeitando quebras de linha quando possível."""
    if len(texto) <= max_chars:
        return [texto]

    partes: list[str] = []
    atual: list[str] = []
    tamanho_atual = 0

    for linha in texto.splitlines():
        linha_limpa = linha.strip()
        if not linha_limpa:
            continue
        adicional = len(linha_limpa) + (1 if atual else 0)
        if atual and tamanho_atual + adicional > max_chars:
            partes.append("\n".join(atual))
            atual = [linha_limpa]
            tamanho_atual = len(linha_limpa)
        elif len(linha_limpa) > max_chars:
            if atual:
                partes.append("\n".join(atual))
                atual = []
                tamanho_atual = 0
            for i in range(0, len(linha_limpa), max_chars):
                partes.append(linha_limpa[i : i + max_chars])
        else:
            atual.append(linha_limpa)
            tamanho_atual += adicional

    if atual:
        partes.append("\n".join(atual))
    return partes


def fatiar_texto_normativo(
    texto: str,
    max_chars: int = 1200,
) -> list[dict[str, str]]:
    """
    Fatia o texto normativo da CVM em chunks com metadado de hierarquia.

    Retorna lista de dicionários com chaves:
    - ``hierarquia_normativa``: caminho hierárquico (ex.: ``CAPÍTULO I > Art. 1º > § 1º``)
    - ``texto_chunk``: conteúdo textual do fragmento
    """
    if not texto or not texto.strip():
        return []

    conteudo = texto
    marcador = "--- TEXTO NORMATIVO ---"
    if marcador in texto:
        _, conteudo = texto.split(marcador, 1)

    capitulo_atual = ""
    secao_atual = ""
    artigo_atual = ""
    paragrafo_atual = ""

    blocos: list[tuple[str, list[str]]] = []
    linhas_atuais: list[str] = []
    hierarquia_atual = "Preâmbulo"

    def _montar_hierarquia() -> str:
        partes = [
            p for p in (capitulo_atual, secao_atual, artigo_atual, paragrafo_atual) if p
        ]
        return " > ".join(partes) if partes else "Preâmbulo"

    def _descarregar_bloco() -> None:
        texto_bloco = "\n".join(linhas_atuais).strip()
        if texto_bloco:
            blocos.append((hierarquia_atual, [texto_bloco]))
        linhas_atuais.clear()

    for linha_bruta in conteudo.splitlines():
        linha = linha_bruta.strip()
        if not linha:
            continue

        if m_cap := _RE_CAPITULO.match(linha):
            _descarregar_bloco()
            capitulo_atual = m_cap.group(1).strip()
            secao_atual = ""
            artigo_atual = ""
            paragrafo_atual = ""
            hierarquia_atual = _montar_hierarquia()
            linhas_atuais.append(linha)
        elif m_sec := _RE_SECAO.match(linha):
            _descarregar_bloco()
            secao_atual = m_sec.group(1).strip()
            artigo_atual = ""
            paragrafo_atual = ""
            hierarquia_atual = _montar_hierarquia()
            linhas_atuais.append(linha)
        elif m_art := _RE_ARTIGO.match(linha):
            _descarregar_bloco()
            artigo_atual = m_art.group(1).strip()
            paragrafo_atual = ""
            hierarquia_atual = _montar_hierarquia()
            linhas_atuais.append(linha)
        elif m_par := _RE_PARAGRAFO.match(linha):
            _descarregar_bloco()
            paragrafo_atual = m_par.group(1).strip()
            hierarquia_atual = _montar_hierarquia()
            linhas_atuais.append(linha)
        else:
            linhas_atuais.append(linha)

    _descarregar_bloco()

    chunks: list[dict[str, str]] = []
    for hierarquia, lista_textos in blocos:
        texto_completo = "\n".join(lista_textos)
        for parte in _quebrar_por_tamanho(texto_completo, max_chars=max_chars):
            chunks.append(
                {
                    "hierarquia_normativa": hierarquia,
                    "texto_chunk": parte,
                }
            )
    return chunks
