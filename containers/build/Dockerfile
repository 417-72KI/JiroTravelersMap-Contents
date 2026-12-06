FROM python@sha256:011aa1ec1331c5ebb4a68eb52c64fe5c8d086f3cd7c2b3ea059cf73e17a7a054

RUN apt-get update \
    && apt-get install -y jq

RUN pip install yq

COPY main.sh /usr/local/bin

ENTRYPOINT [ "main.sh" ]
