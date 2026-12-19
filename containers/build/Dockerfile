FROM python@sha256:2d4fa0a0c2515ae59ee92e755ccb879b7ad866facc480982ba09fd08865ff1c6

RUN apt-get update \
    && apt-get install -y jq

RUN pip install yq

COPY main.sh /usr/local/bin

ENTRYPOINT [ "main.sh" ]
