FROM python:3.11-slim-bookworm

RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates cmake g++ git libgl1 libegl1 libglib2.0-0 \
        libgles2-mesa-dev libglew-dev libglfw3-dev libglm-dev \
        libgomp1 libsm6 libxext6 libxi6 libxkbcommon0 libxrender1 wget zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

ARG INFINIGEN_COMMIT=3a33ea7191a9cece395eb572ee6136643b3c2a80
ENV INFINIGEN_COMMIT=${INFINIGEN_COMMIT}
WORKDIR /opt/infinigen
RUN git init && \
    git remote add origin https://github.com/princeton-vl/infinigen.git && \
    git fetch --depth 1 origin "$INFINIGEN_COMMIT" && \
    git checkout --detach FETCH_HEAD
# The legacy cap selects a source build on Python 3.11. Use the 0.20 wheel.
RUN sed -i 's/scikit-image<0.20.0/scikit-image==0.20.0/' pyproject.toml && \
    INFINIGEN_MINIMAL_INSTALL=True pip install --no-cache-dir -e '.[infinigen1]'

COPY generate.py preview.py /opt/house_generation/
ENTRYPOINT ["python", "/opt/house_generation/generate.py"]
