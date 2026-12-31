FROM mambaorg/micromamba:latest
USER root
ENV HOME=/tmp
RUN micromamba install -y -n base -c conda-forge gpaw gpaw-data ase scipy && micromamba clean --all --yes
ENV PATH="/opt/conda/bin:$PATH"
# PAW datasets and basis sets come from the conda-forge gpaw-data dependency
RUN mkdir -p /workspace
RUN useradd -u 1000 -m -s /bin/bash timequant \
    && chown -R timequant:timequant /workspace
COPY common/entrypoint-wrapper.sh /usr/local/bin/entrypoint-wrapper.sh
RUN chmod 755 /usr/local/bin/entrypoint-wrapper.sh
USER timequant
WORKDIR /workspace
ENTRYPOINT ["/usr/local/bin/entrypoint-wrapper.sh"]
CMD ["gpaw"]
