FROM python@sha256:a62a9a21974823f90fc87694625e28303125bfd0ded6920829d6bd068714d3ad

RUN apt-get update \
    && apt-get install -y jq

RUN pip install yq

COPY main.sh /usr/local/bin

ENTRYPOINT [ "main.sh" ]
