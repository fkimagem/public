#!/usr/bin/env python3
"""Gera ou sobrescreve boards.min.json na mesma pasta deste script."""

import json
import sys
from pathlib import Path


def main() -> int:
    pasta = Path(__file__).resolve().parent
    origem = pasta / "boards.json"
    destino = pasta / "boards.min.json"

    try:
        # Aceita UTF-8 com ou sem BOM.
        original = origem.read_bytes()
        dados = json.loads(original.decode("utf-8-sig"))

        # Remove a formatacao e preserva os espacos dentro das strings.
        minificado = json.dumps(
            dados,
            ensure_ascii=False,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")

        # Grava somente depois de interpretar e serializar todo o JSON.
        # Se o arquivo de destino existir, ele sera sobrescrito.
        destino.write_bytes(minificado)

    except json.JSONDecodeError as erro:
        print(
            f"Erro: boards.json invalido na linha {erro.lineno}, "
            f"coluna {erro.colno}: {erro.msg}",
            file=sys.stderr,
        )
        return 1

    except (OSError, UnicodeError, ValueError) as erro:
        print(f"Erro ao minificar: {erro}", file=sys.stderr)
        return 1

    reducao = (1 - len(minificado) / len(original)) * 100
    print(f"Gerado: {destino}")
    print(f"Tamanho original: {len(original)} bytes")
    print(f"Tamanho minificado: {len(minificado)} bytes")
    print(f"Reducao: {reducao:.2f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())