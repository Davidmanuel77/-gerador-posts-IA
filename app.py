#!/usr/bin/env python3
"""Programa simples para organizar e resolver problemas do dia a dia no bairro."""

from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import List

DATA_FILE = Path("bairro_problemas.json")


@dataclass
class Problema:
    id: int
    descricao: str
    local: str
    categoria: str
    urgencia: str
    status: str
    criado_em: str


SUGESTOES = {
    "iluminacao": [
        "Verifique se o poste está apagado todas as noites.",
        "Registre a ocorrência na prefeitura ou concessionária de energia.",
        "Peça apoio de vizinhos para reforçar o pedido.",
    ],
    "lixo": [
        "Confirme o dia correto da coleta no seu bairro.",
        "Organize um mutirão rápido com vizinhos se for seguro.",
        "Solicite limpeza pública pelo canal da prefeitura.",
    ],
    "barulho": [
        "Converse de forma respeitosa com o responsável.",
        "Registre horários e recorrência do barulho.",
        "Acione a guarda municipal se necessário.",
    ],
    "transito": [
        "Anote horários de maior risco.",
        "Solicite sinalização ou faixa de pedestre à prefeitura.",
        "Promova abaixo-assinado com moradores da rua.",
    ],
}


def carregar_problemas() -> List[Problema]:
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as handle:
        dados = json.load(handle)
    return [Problema(**item) for item in dados]


def salvar_problemas(problemas: List[Problema]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as handle:
        json.dump([asdict(p) for p in problemas], handle, ensure_ascii=False, indent=2)


def proximo_id(problemas: List[Problema]) -> int:
    if not problemas:
        return 1
    return max(p.id for p in problemas) + 1


def solicitar_campo(rotulo: str) -> str:
    valor = ""
    while not valor:
        valor = input(f"{rotulo}: ").strip()
    return valor


def adicionar_problema(problemas: List[Problema]) -> None:
    print("\nCadastro de novo problema")
    descricao = solicitar_campo("Descrição do problema")
    local = solicitar_campo("Local (rua, ponto de referência)")
    categoria = solicitar_campo("Categoria (iluminacao, lixo, barulho, transito, outros)")
    urgencia = solicitar_campo("Urgência (baixa, media, alta)")

    problema = Problema(
        id=proximo_id(problemas),
        descricao=descricao,
        local=local,
        categoria=categoria.lower(),
        urgencia=urgencia.lower(),
        status="aberto",
        criado_em=datetime.now().strftime("%Y-%m-%d %H:%M"),
    )
    problemas.append(problema)
    salvar_problemas(problemas)
    print(f"Problema #{problema.id} registrado com sucesso.\n")


def listar_problemas(problemas: List[Problema]) -> None:
    if not problemas:
        print("\nNenhum problema registrado ainda.\n")
        return

    print("\nProblemas cadastrados:")
    for problema in problemas:
        print(
            f"#{problema.id} | {problema.descricao} | {problema.local} | "
            f"{problema.categoria} | {problema.urgencia} | {problema.status} | {problema.criado_em}"
        )
    print()


def resolver_problema(problemas: List[Problema]) -> None:
    if not problemas:
        print("\nNenhum problema para resolver.\n")
        return

    listar_problemas(problemas)
    try:
        alvo = int(solicitar_campo("Informe o ID do problema resolvido"))
    except ValueError:
        print("ID inválido.\n")
        return

    for problema in problemas:
        if problema.id == alvo:
            problema.status = "resolvido"
            salvar_problemas(problemas)
            print("Status atualizado para resolvido.\n")
            return

    print("ID não encontrado.\n")


def sugerir_acoes() -> None:
    categoria = solicitar_campo("Categoria para sugestões")
    sugestoes = SUGESTOES.get(categoria.lower())

    if not sugestoes:
        print("\nSem sugestões específicas. Tente uma categoria conhecida.\n")
        return

    print("\nSugestões de ação:")
    for item in sugestoes:
        print(f"- {item}")
    print()


def mostrar_menu() -> None:
    print("""
==== Resolutor de Problemas do Bairro ====
1) Registrar novo problema
2) Listar problemas
3) Marcar problema como resolvido
4) Ver sugestões de ação
5) Sair
""")


def main() -> None:
    problemas = carregar_problemas()

    while True:
        mostrar_menu()
        escolha = input("Selecione uma opção: ").strip()

        if escolha == "1":
            adicionar_problema(problemas)
        elif escolha == "2":
            listar_problemas(problemas)
        elif escolha == "3":
            resolver_problema(problemas)
        elif escolha == "4":
            sugerir_acoes()
        elif escolha == "5":
            print("Até logo!")
            break
        else:
            print("Opção inválida.\n")


if __name__ == "__main__":
    main()
