#!/bin/bash
# Corre una lista de pruebas UNA POR UNA (nunca en paralelo).
# uso: bash correr_lista.sh lista.txt salida.log
# Cada prueba deja su salida en rv/out_<nombre>.log; en salida.log quedan las últimas líneas
# (el veredicto) y el código de salida. Hay que leer el veredicto, no solo el código.
cd "$(dirname "$0")"
export LANG=es_MX.UTF-8 LANGUAGE=es_MX   # el navegador de las pruebas en español (si no, el juego arranca en inglés)
mkdir -p rv; : > "$2"
while read -r t; do [ -z "$t" ] && continue
  s=$(date +%s); echo "== $t" >> "$2"; n=$(basename "$(echo $t | tr ' ' '_')")
  timeout 900 python3 -u $t > rv/out_$n.log 2>&1; ec=$?
  e=$(( $(date +%s)-s ))
  tail -12 rv/out_$n.log | cut -c1-300 >> "$2"; echo "-- exit $ec en ${e}s" >> "$2"
done < "$1"
echo FIN >> "$2"
