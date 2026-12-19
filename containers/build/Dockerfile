FROM python@sha256:8592c9bbf1784fcd1527a9da79da79ee3cb292f691f680405ba70839f0f996f0

RUN apt-get update \
    && apt-get install -y jq

RUN pip install yq

COPY main.sh /usr/local/bin

ENTRYPOINT [ "main.sh" ]
