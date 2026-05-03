#!/bin/bash
# Trabalho Prático - Parte 1: Automatização em Bash

echo "--- A iniciar a organização de ficheiros ---"

# Criar pastas para organizar os dados
mkdir -p Documentos_Texto
mkdir -p Ficheiros_Log

# Mover ficheiros .txt e .log para as respetivas pastas
# O '2>/dev/null' evita mensagens de erro se não existirem ficheiros
mv *.txt Documentos_Texto/ 2>/dev/null
mv *.log Ficheiros_Log/ 2>/dev/null

echo "Organização concluída com sucesso!"