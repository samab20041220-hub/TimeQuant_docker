FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    openmpi-bin ca-certificates \
    python3 python3-pip \
    && rm -rf /var/lib/apt/lists/* \
    && pip3 install --no-cache-dir numpy scipy ase
RUN mkdir -p /workspace
RUN useradd -u 1000 -m -s /bin/bash timequant \
    && chown -R timequant:timequant /workspace
# VASP is BYOB: placeholder binary, to be replaced by the licensed vasp_std
# It must fail: a placeholder that exits 0 reports a calculation that never ran.
RUN printf '#!/bin/sh\necho "VASP is not included (licensed software): mount your own vasp_std over /usr/local/bin/vasp_std" >&2\nexit 127\n' > /usr/local/bin/vasp_std && chmod 755 /usr/local/bin/vasp_std
COPY common/entrypoint-wrapper.sh /usr/local/bin/entrypoint-wrapper.sh
RUN chmod 755 /usr/local/bin/entrypoint-wrapper.sh
USER timequant
WORKDIR /workspace
ENTRYPOINT ["/usr/local/bin/entrypoint-wrapper.sh", "vasp_std"]
