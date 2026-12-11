FROM python@sha256:d7b6a37ac99f6b70421289ab39653d5afa3442dbf8da38fe9da1faed005561d8

RUN apt-get update \
    && apt-get install -y jq

RUN pip install yq

COPY main.sh /usr/local/bin

ENTRYPOINT [ "main.sh" ]
