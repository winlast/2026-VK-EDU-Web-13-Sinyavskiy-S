#!/bin/sh
set -eu

container=$(docker compose ps -q nginx)
network=$(docker inspect -f '{{range $name, $value := .NetworkSettings.Networks}}{{$name}}{{end}}' "$container")
image=httpd:2.4-alpine
ab() {
    docker run --rm --network "$network" --entrypoint /usr/local/apache2/bin/ab "$image" "$@"
}

measure() {
    printf '\n%s\n\n' "$1"
    ab -n 1500 -c 10 -s 10 -q "$2"
}

ab -n 2 -c 1 -q http://nginx/benchmark/cached/ >/dev/null
measure '1. Static file through nginx' http://nginx/sample.html
measure '2. Static file through Gunicorn' http://wsgi-demo:8081/sample.html
measure '3. Dynamic response through Gunicorn' http://wsgi-demo:8081/benchmark/
measure '4. Dynamic response through nginx without cache' http://nginx/benchmark/
measure '5. Dynamic response through nginx with cache' http://nginx/benchmark/cached/
