FROM python@sha256:9a432b7f5e2d651c668113227e93fac71728470ccc792061e903c2f074741028

RUN apt-get update \
    && apt-get install -y jq

RUN pip install yq

COPY main.sh /usr/local/bin

ENTRYPOINT [ "main.sh" ]
