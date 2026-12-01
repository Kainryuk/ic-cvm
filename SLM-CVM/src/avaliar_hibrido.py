"""
Executor de bateria de testes para validar o roteamento híbrido da CVM.
Modo --offline valida recuperação de fontes e roteamento em segundos (sem chamar LLM).
Modo --online executa também a geração completa de resposta no Ollama.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

try:
    from src.consultar_cvm import (
        RESPOSTA_NAO_ENTENDI,
        RESPOSTA_SEM_CONHECIMENTO,
        _buscar_contexto_rag,
        _carregar_indice,
        _eh_pergunta_panoramica,
        _extrair_numeros_citados,
        _mensagem_sem_resultado,
        buscar_normas,
        consultar_hibrido,
    )
except ModuleNotFoundError:
    from consultar_cvm import (
        RESPOSTA_NAO_ENTENDI,
        RESPOSTA_SEM_CONHECIMENTO,
        _buscar_contexto_rag,
        _carregar_indice,
        _eh_pergunta_panoramica,
        _extrair_numeros_citados,
        _mensagem_sem_resultado,
        buscar_normas,
        consultar_hibrido,
    )

BATERIA_PATH = Path("tests/bateria_hibrida_cvm.json")

try:
    import psycopg2

    _RAG_ERRORS: tuple[type[BaseException], ...] = (
        OSError,
        ConnectionError,
        ValueError,
        RuntimeError,
        psycopg2.Error,
    )
except ImportError:
    _RAG_ERRORS = (OSError, ConnectionError, ValueError, RuntimeError)


def _extrair_numeros_fontes(fontes: list[str]) -> set[str]:
    nums: set[str] = set()
    for f in fontes:
        for m in re.findall(r"\b(\d{1,3})\b", f):
            nums.add(str(int(m)))
    return nums


def avaliar_caso_offline(caso: dict, indice: list[dict], usar_rag: bool = True) -> dict:
    pergunta = caso["pergunta"]
    esperado = caso["esperado"]
    normas_esp = set(caso.get("normas_esperadas", []))

    if _eh_pergunta_panoramica(pergunta):
        itens = buscar_normas(pergunta, indice)
        fontes = [str(i.get("norma")) for i in itens]
        estrategia = "Índice panorâmico"
    else:
        fontes_rag: list[str] = []
        melhor_score = 0.0
        if usar_rag:
            try:
                _, fontes_rag = _buscar_contexto_rag(pergunta, top_k=5)
                for f in fontes_rag:
                    m = re.search(r"score=([0-9.]+)", f)
                    if m:
                        melhor_score = max(melhor_score, float(m.group(1)))
            except _RAG_ERRORS:
                fontes_rag = []

        limiar_rag = 0.40 if _extrair_numeros_citados(pergunta) else 0.50
        if fontes_rag and melhor_score >= limiar_rag:
            fontes = fontes_rag
            estrategia = "RAG pgvector+lexical"
        else:
            itens = buscar_normas(pergunta, indice)
            fontes = [str(i.get("norma")) for i in itens]
            estrategia = "Fallback acervo local"

    if esperado == "encontrar":
        nums_obtidos = _extrair_numeros_fontes(fontes)
        passou = bool(fontes) and (not normas_esp or bool(normas_esp & nums_obtidos))
    elif esperado == "nao_entendi":
        msg = _mensagem_sem_resultado(pergunta) if not fontes else ""
        passou = not fontes and msg == RESPOSTA_NAO_ENTENDI
    else:
        msg = _mensagem_sem_resultado(pergunta) if not fontes else ""
        passou = not fontes and msg == RESPOSTA_SEM_CONHECIMENTO

    return {
        "id": caso["id"],
        "categoria": caso["categoria"],
        "estrategia": estrategia,
        "passou": passou,
        "fontes": fontes[:3],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Avaliador da bateria híbrida CVM.")
    ap.add_argument("--online", action="store_true", help="Chama também o LLM no Ollama.")
    ap.add_argument("--sem-rag", action="store_true", help="Testa apenas roteamento local (sem pgvector).")
    args = ap.parse_args()

    dados = json.loads(BATERIA_PATH.read_text(encoding="utf-8"))
    casos = dados["casos"]
    indice = _carregar_indice()

    aprovados = 0
    for caso in casos:
        if args.online:
            resp, fontes, est = consultar_hibrido(caso["pergunta"])
            print(f"[{caso['id']}] ({est}) -> {fontes[:2]} | resp={resp[:90]}...")
            res_ok = bool(fontes) if caso["esperado"] == "encontrar" else not fontes
        else:
            r = avaliar_caso_offline(caso, indice, usar_rag=not args.sem_rag)
            res_ok = r["passou"]
            status = "OK" if res_ok else "FALHA"
            print(f"[{status}] {r['id']} ({r['categoria']}) [{r['estrategia']}] -> {r['fontes']}")
        if res_ok:
            aprovados += 1

    print(f"\nResumo: {aprovados}/{len(casos)} casos aprovados.")
    return 0 if aprovados == len(casos) else 1


if __name__ == "__main__":
    raise SystemExit(main())
