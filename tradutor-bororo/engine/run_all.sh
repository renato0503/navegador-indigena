#!/bin/sh
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Fabrício Ferraz Gerardi
# Refaz todos os dados do tradutor a partir de uma cópia do Bororo-Corpus.
# Uso: sh run_all.sh ~/Bororo-Corpus [pasta-com-heldout-anterior]
set -e
export PYTHONHASHSEED=0  # ordem fixa nos conjuntos: resultados idênticos a cada rodada
REPO=${1:?caminho do Bororo-Corpus}
KEEP=${2:+--keep-heldout $2}
python3 build_data.py --repo "$REPO" $KEEP
python3 learn_lexicon.py --memory memory          # 1ª passada: memória completa
python3 align_check.py "$REPO"
python3 clean_memory.py "$REPO"
python3 learn_lexicon.py --memory memory_filtrada # 2ª passada: memória limpa
