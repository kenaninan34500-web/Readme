#!/bin/bash
# A relancer jusqu'a « FIN ». S'arrete seul apres 9 min pour tenir dans une commande.
D=$(cd "$(dirname "$0")"; pwd); S=$SECONDS; cd "$1"
while [ $((SECONDS-S)) -lt 540 ]; do timeout $((575-SECONDS+S)) ~/yt/v/bin/python "$D/voix.py" 2>/dev/null | tee -a voix.log | grep -E "^(L|DEPASSE|ECHEC|FIN)"; tail -1 voix.log | grep -q "^FIN" && break; done
echo "faites : $(ls vo/*.wav 2>/dev/null | wc -l) / $(grep -c . lines.txt)"
