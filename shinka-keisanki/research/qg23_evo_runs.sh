for s in $(seq 10 29); do PYTHONIOENCODING=utf-8 python qg20_evolve.py $s 600 | tail -2 | tr '\n' ' '; echo " seed=$s"; done
