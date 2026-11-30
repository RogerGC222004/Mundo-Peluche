#!/bin/bash
# Corre una lista de pruebas UNA POR UNA (nunca en paralelo).
# uso: bash correr_lista.sh lista.txt salida.log
# Cada prueba deja su salida en rv/out_<nombre>.log. Al final, salida.log trae un RESUMEN:
# cuántas salieron bien y, de las que no, por qué (líneas MAL, sin ningún BIEN, error de Python o se pasó del tiempo).
# Toda prueba debe imprimir líneas «BIEN …» / «MAL  …»; una prueba sin ningún BIEN cuenta como problema.
cd "${PRUEBAS_DIR:-$(dirname "$0")}"
export LANG=es_MX.UTF-8 LANGUAGE=es_MX   # el navegador de las pruebas en español (si no, el juego arranca en inglés)
mkdir -p rv; : > "$2"; ok=0; malas=(); total=0; t0=$(date +%s)
while read -r t; do [ -z "$t" ] && continue
  s=$(date +%s); echo "== $t" >> "$2"; n=$(basename "$(echo $t | tr ' ' '_')"); f=rv/out_$n.log
  timeout 900 python3 -u $t > $f 2>&1; ec=$?
  e=$(( $(date +%s)-s )); total=$((total+1))
  nb=$(grep -c "^BIEN" $f); nm=$(grep -c "^MAL" $f); tb=$(grep -c "^Traceback" $f)
  grep -E "^MAL|^Traceback|Error:" $f | cut -c1-300 >> "$2"
  echo "-- ${nb} bien, ${nm} mal, exit $ec, ${e}s" >> "$2"
  if [ $nm -eq 0 ] && [ $nb -gt 0 ] && [ $tb -eq 0 ] && [ $ec -eq 0 ]; then ok=$((ok+1))
  else why=""; [ $nm -gt 0 ] && why="$nm MAL"; [ $nb -eq 0 ] && why="$why sin BIEN"; [ $tb -gt 0 ] && why="$why error"; [ $ec -eq 124 ] && why="$why se pasó del tiempo"
    malas+=("$t:$why"); fi
done < "$1"
{ echo "FIN"; echo "RESUMEN: $ok de $total bien en $(( ($(date +%s)-t0)/60 )) min"; for m in "${malas[@]}"; do echo "  PROBLEMA $m"; done; } >> "$2"
