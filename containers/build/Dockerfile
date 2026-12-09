FROM python@sha256:53c23e1694e2079144ccbbf3906a1a0738c9ee86afbd16cf82196aa4275f2a5e

RUN apt-get update \
    && apt-get install -y jq

RUN pip install yq

COPY main.sh /usr/local/bin

ENTRYPOINT [ "main.sh" ]
