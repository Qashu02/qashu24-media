for i in $(seq 40); do SKIP=1 node render.js ../out 1080 $1 && break; sleep 3; done
