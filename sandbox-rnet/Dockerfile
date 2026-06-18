    FROM swr.cn-north-4.myhuaweicloud.com/claw/scienceclaw-sandbox:release-v0.0.4
    USER root
    RUN /opt/python3.12/bin/pip install rdkit
    RUN curl -L https://micro.mamba.pm/api/micromamba/linux-aarch64/latest \
          | tar -xj -C /usr/local/bin --strip-components=1 bin/micromamba \
     && micromamba create -y -p /opt/xtbenv -c conda-forge xtb \
     && micromamba clean -a -y
    ENV PATH=/opt/xtbenv/bin:$PATH

