#!/bin/sh
# À exécuter DANS le conteneur Ollama. Crée le modèle « tuniguide-assistant » à partir du fichier
# /tmp/tuniguide-assistant.gguf, en reprenant le gabarit de prompt et les paramètres de llama3.2:3b.
set -e
GGUF=${1:-/tmp/tuniguide-assistant.gguf}
NOM=${2:-tuniguide-assistant}

[ -f "$GGUF" ] || { echo "Fichier $GGUF introuvable dans le conteneur"; exit 1; }
ollama show --modelfile llama3.2:3b \
  | grep -v '^#' \
  | sed "s|^FROM .*|FROM $GGUF|" \
  | awk '/^LICENSE/{exit} {print}' > /tmp/Modelfile
ollama create "$NOM" -f /tmp/Modelfile
rm -f "$GGUF" /tmp/Modelfile
ollama list
