FROM ubuntu
RUN apt-get update && apt-get install -y clang g++ git cmake make libgmp-dev

COPY . .
RUN clang main.c -Wall -Wextra -O2 -march=native -std=c11 -pedantic -lgmp

RUN chmod +x ./entrypoint.sh

ENTRYPOINT [ "./entrypoint.sh"]
