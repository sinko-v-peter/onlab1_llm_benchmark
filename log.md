Git repo létrehozása

####(readme.md megírása)

Üzenet írása Varga Pálnak

Docker + Ollama kiválasztása és indoklása

- Könyvtárstruktúra létrehozása
```
mkdir docker
mkdir src
mkdir figures
mkdir results
mkdir data
mkdir notes
mkdir tests
```

- requirements.txt létrehozása
```
langchain
langchain-ollama
requests
httpx
pandas
numpy
matplotlib
tqdm
datasets
psutil
python-dotenv
```

- docker/Dockerfile létrehozása
```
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

```

- docker-compose.yml létrehozása
```
version: "3.9"

services:
  ollama:
    image: ollama/ollama:latest
    container_name: ollama
    restart: unless-stopped
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: ["gpu"]

  app:
    build:
      context: .
      dockerfile: docker/Dockerfile
    container_name: onlab-app
    restart: unless-stopped
    depends_on:
      - ollama
    working_dir: /workspace
    volumes:
      - .:/workspace
    environment:
      - OLLAMA_HOST=http://ollama:11434
    command: ["bash", "-c", "tail -f /dev/null"]

volumes:
  ollama_data:
```

- Konténerek felhúzása
```
docker compose up -d --build
```

- Ellenőrzés
```
docker ps
```

- Belépés az ollama konténerbe
```
docker exec -it ollama bash
```

- modellek telepítése, ellenőrzése
```
ollama pull qwen2.5-coder:0.5b
ollama pull phi3.5
ollama pull deepseek-r1:8b
ollama list 
```
    - kimenet:
```
NAME                  ID              SIZE      MODIFIED
deepseek-r1:8b        6995872bfe4c    5.2 GB    5 seconds ago
phi3.5:latest         61819fb370a3    2.2 GB    4 minutes ago
qwen2.5-coder:0.5b    4ff64a7f502a    397 MB    6 minutes ago
```

teszt futtatás:

```
python tests/test_three_models_http.py
```

    - kimenet 2:
```
Using Ollama host: http://ollama:11434

================================================================================
MODEL: qwen2.5-coder:0.5b | TASK: reading_comprehension
--------------------------------------------------------------------------------
Latency: 4.82 s
Tokens: prompt=68, completion=3, total=71

Response preview:
session management

================================================================================
MODEL: qwen2.5-coder:0.5b | TASK: reasoning
--------------------------------------------------------------------------------
Latency: 2.17 s
Tokens: prompt=56, completion=91, total=147

Response preview:
1. **Network congestion:** The device is unable to gain sufficient bandwidth to connect to the 5G network due to excessive traffic or interference from other devices. 2. **Incorrect credentials:** The device's username or password might not be valid or have expired, leading to unauthorized access and connectivity issues. 3. **Device hardware failure:** There could be a defect in the device's [...]

================================================================================
MODEL: qwen2.5-coder:0.5b | TASK: code_generation
--------------------------------------------------------------------------------
Latency: 4.61 s
Tokens: prompt=74, completion=248, total=322

Response preview:
To parse a log line according to the given format, you can use the following Python function: ```python def parse_log_line(log_line): # Split the log line into its components using the provided delimiters components = log_line.split() # Extract the required information from the components level = components[0] timestamp = components[1] module = components[2] message = ' [...]

================================================================================
MODEL: phi3.5 | TASK: reading_comprehension
--------------------------------------------------------------------------------
Latency: 13.86 s
Tokens: prompt=55, completion=205, total=260

Response preview:
The 5G Core Network'thy Mobile Network Operators (MNOs) or Service Providers typically handle the task of managing user sessions within a network infrastructure, irrespective of whether it’s an LTE-based system from previous generations or newer systems like those based on mmWave frequencies. In more technical terms and specific to 5G networks: Session Management is usually handled by [...]

================================================================================
MODEL: phi3.5 | TASK: reasoning
--------------------------------------------------------------------------------
Latency: 7.64 s
Tokens: prompt=40, completion=145, total=185

Response preview:
- Faulty or outdated device hardware not compatible with current 5G NR (New Radio) standards and specifications, such as insufficient processing power or lack of necessary chipsets for beamforming technology used by modern networks. - Incorrect network settings on the phone's software side that prevent it from accessing advanced features like dynamic spectrum allocation required to connect [...]

================================================================================
MODEL: phi3.5 | TASK: code_generation
--------------------------------------------------------------------------------
Latency: 31.41 s
Tokens: prompt=64, completion=465, total=529

Response preview:
Here is a simple Python function to parse such a log line into a dictionary. This example assumes that the input string will always be correctly formatted: ```python import re def parse_log_line(log_line): # Regular expression pattern for parsing '[LEVEL] [TIMESTAMP] [MODULE] message...' log line structure. pattern = r'\[(.*?)\] \(([^)]+)\) (.*?)\.(.*)' match = re.match(pattern, log_line) if [...]

================================================================================
MODEL: deepseek-r1:8b | TASK: reading_comprehension
--------------------------------------------------------------------------------
Latency: 67.73 s
Tokens: prompt=41, completion=382, total=423

Response preview:
The component responsible for managing user sessions is **session management**.

================================================================================
MODEL: deepseek-r1:8b | TASK: reasoning
--------------------------------------------------------------------------------
Latency: 102.52 s
Tokens: prompt=29, completion=575, total=604

Response preview:
Okay, as a telecom engineer, here are 3 plausible root causes for a device being unable to attach to the 5G network: * **Device Hardware/Software Issues:** The device's 5G modem or radio transceiver itself may have a hardware fault, is incompatible with the network, or has a software bug preventing successful initialization or communication during the attachment process. This could include [...]

================================================================================
MODEL: deepseek-r1:8b | TASK: code_generation
--------------------------------------------------------------------------------
Traceback (most recent call last):
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 534, in _make_request
    response = conn.getresponse()
               ^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/connection.py", line 565, in getresponse
    httplib_response = super().getresponse()
                       ^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/http/client.py", line 1395, in getresponse
    response.begin()
  File "/usr/local/lib/python3.11/http/client.py", line 325, in begin
    version, status, reason = self._read_status()
                              ^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/http/client.py", line 286, in _read_status
    line = str(self.fp.readline(_MAXLINE + 1), "iso-8859-1")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
TimeoutError: timed out

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/usr/local/lib/python3.11/site-packages/requests/adapters.py", line 644, in send
    resp = conn.urlopen(
           ^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 841, in urlopen
    retries = retries.increment(
              ^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/util/retry.py", line 474, in increment
    raise reraise(type(error), error, _stacktrace)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/util/util.py", line 39, in reraise
    raise value
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 787, in urlopen
    response = self._make_request(
               ^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 536, in _make_request
    self._raise_timeout(err=e, url=url, timeout_value=read_timeout)
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 367, in _raise_timeout
    raise ReadTimeoutError(
urllib3.exceptions.ReadTimeoutError: HTTPConnectionPool(host='ollama', port=11434): Read timed out. (read timeout=600)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/workspace/tests/test_three_models_http.py", line 84, in <module>
    main()
  File "/workspace/tests/test_three_models_http.py", line 60, in main
    result = call_model(model, prompt)
             ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/tests/test_three_models_http.py", line 35, in call_model
    resp = requests.post(
           ^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/api.py", line 115, in post
    return request("post", url, data=data, json=json, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/api.py", line 59, in request
    return session.request(method=method, url=url, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/sessions.py", line 589, in request
    resp = self.send(prep, **send_kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/sessions.py", line 703, in send
    r = adapter.send(request, **kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/adapters.py", line 690, in send
    raise ReadTimeout(e, request=request)
requests.exceptions.ReadTimeout: HTTPConnectionPool(host='ollama', port=11434): Read timed out. (read timeout=600)
```

    - kimenet 2:
```
Using Ollama host: http://ollama:11434

================================================================================
MODEL: qwen2.5-coder:0.5b | TASK: reading_comprehension
--------------------------------------------------------------------------------
Latency: 6.27 s
Tokens: prompt=68, completion=18, total=86

Response preview:
The component responsible for managing user sessions in 5G core network is session management.

================================================================================
MODEL: qwen2.5-coder:0.5b | TASK: reasoning
--------------------------------------------------------------------------------
Latency: 2.00 s
Tokens: prompt=56, completion=98, total=154

Response preview:
1. Insufficient battery: The device may be unable to charge or discharging at the correct rate, leading to instability and potential failure. 2. Lack of connectivity: The device may not be able to access the internet or connect to the 5G network, which is essential for data transfer. 3. Incompatible hardware: The device may not be compatible with the 5G network due to incorrect firmware, [...]

================================================================================
MODEL: qwen2.5-coder:0.5b | TASK: code_generation
--------------------------------------------------------------------------------
Latency: 7.88 s
Tokens: prompt=74, completion=409, total=483

Response preview:
Here's a Python function to parse a log line according to the specified format: ```python import re def parse_log_line(log_line): # Define the regex pattern for parsing the log line pattern = r'\[([A-Za-z0-9]+)\] \[(.+)\] \[([A-Za-z0-9]+)\] (.+?)' # Use regular expression to match the log line match = re.match(pattern, log_line) if match: level = match.group(1) timestamp = match.group(2) [...]

================================================================================
MODEL: phi3.5 | TASK: reading_comprehension
--------------------------------------------------------------------------------
Latency: 9.39 s
Tokens: prompt=55, completion=132, total=187

Response preview:
The component of the 5G Core Network that' extraneous information aside, it explicitly handles "session management." Thusly, in regard to your query about which element within this network architecture takes on the task of regulating user interactions or 'sessions,' we can deduce with reasonable certainty from the provided description. The answer is session management itself — an essential [...]

================================================================================
MODEL: phi3.5 | TASK: reasoning
--------------------------------------------------------------------------------
Latency: 11.50 s
Tokens: prompt=40, completion=204, total=244

Response preview:
- Faulty or outdated networking equipment: The device's built-in hardware (e.g., modem, antenna) may be malfunctioning due to wear and tear, manufacturing defects, or simply because it was not designed for the latest standards required by modern 5G networks. - Incompatible software drivers on the smartphone/device: The operating system's network stack might lack proper implementations of [...]

================================================================================
MODEL: phi3.5 | TASK: code_generation
--------------------------------------------------------------------------------
Latency: 25.75 s
Tokens: prompt=64, completion=318, total=382

Response preview:
def parse_log_line(log_line): import re # Regular expression pattern to match the log line components pattern = r'\[(.*?)\] \[(.*?)\] \[(.*?)\] (.*)' # Search for a match in the provided log line using regular expressions match = re.match(pattern, log_line) if match: level, timestamp, module, message = match.groups() return { 'level': level.strip(), 'timestamp': timestamp.strip(), 'module': [...]

================================================================================
MODEL: deepseek-r1:8b | TASK: reading_comprehension
--------------------------------------------------------------------------------
Latency: 49.25 s
Tokens: prompt=41, completion=285, total=326

Response preview:
The component responsible for managing user sessions is **session management**.

================================================================================
MODEL: deepseek-r1:8b | TASK: reasoning
--------------------------------------------------------------------------------
Latency: 131.76 s
Tokens: prompt=29, completion=687, total=716

Response preview:
Okay, as a telecom engineer, here are 3 plausible root causes for a device being unable to attach to the 5G network: * **Device-Side Issues:** * **Faulty 5G Radio Hardware:** The device's internal 5G modem or antenna assembly could be physically damaged or malfunctioning, preventing it from establishing communication with the 5G base station (gNB). * **Software/Firmware Glitch:** A bug in [...]

================================================================================
MODEL: deepseek-r1:8b | TASK: code_generation
--------------------------------------------------------------------------------
Traceback (most recent call last):
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 534, in _make_request
    response = conn.getresponse()
               ^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/connection.py", line 565, in getresponse
    httplib_response = super().getresponse()
                       ^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/http/client.py", line 1395, in getresponse
    response.begin()
  File "/usr/local/lib/python3.11/http/client.py", line 325, in begin
    version, status, reason = self._read_status()
                              ^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/http/client.py", line 286, in _read_status
    line = str(self.fp.readline(_MAXLINE + 1), "iso-8859-1")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
TimeoutError: timed out

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/usr/local/lib/python3.11/site-packages/requests/adapters.py", line 644, in send
    resp = conn.urlopen(
           ^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 841, in urlopen
    retries = retries.increment(
              ^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/util/retry.py", line 474, in increment
    raise reraise(type(error), error, _stacktrace)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/util/util.py", line 39, in reraise
    raise value
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 787, in urlopen
    response = self._make_request(
               ^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 536, in _make_request
    self._raise_timeout(err=e, url=url, timeout_value=read_timeout)
  File "/usr/local/lib/python3.11/site-packages/urllib3/connectionpool.py", line 367, in _raise_timeout
    raise ReadTimeoutError(
urllib3.exceptions.ReadTimeoutError: HTTPConnectionPool(host='ollama', port=11434): Read timed out. (read timeout=600)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/workspace/tests/test_three_models_http.py", line 84, in <module>
    main()
  File "/workspace/tests/test_three_models_http.py", line 60, in main
    result = call_model(model, prompt)
             ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/tests/test_three_models_http.py", line 35, in call_model
    resp = requests.post(
           ^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/api.py", line 115, in post
    return request("post", url, data=data, json=json, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/api.py", line 59, in request
    return session.request(method=method, url=url, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/sessions.py", line 589, in request
    resp = self.send(prep, **send_kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/sessions.py", line 703, in send
    r = adapter.send(request, **kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/requests/adapters.py", line 690, in send
    raise ReadTimeout(e, request=request)
requests.exceptions.ReadTimeout: HTTPConnectionPool(host='ollama', port=11434): Read timed out. (read timeout=600)
```

- gpu használat teszt:
```
docker exec -it ollama bash
nvidia-smi -l 1
```

- langchain teszt:
```
cd /workspace
python tests/test_three_models_langchain.py
```