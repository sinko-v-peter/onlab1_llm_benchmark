FROM python:3.11-slim

# Alap csomagok a fordításhoz, hálózati tesztekhez
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    git \
    procps \
 && rm -rf /var/lib/apt/lists/*

# Munkakönyvtár a konténeren belül
WORKDIR /workspace

# requirements.txt bemásolása és csomagok telepítése
COPY requirements.txt /workspace/requirements.txt

RUN pip install --no-cache-dir -r /workspace/requirements.txt

# Alapértelmezett parancs: interaktív shell
CMD ["bash"]
