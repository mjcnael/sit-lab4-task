### 1. Dockerfile

```sh
docker build -f Dockerfile -t app:single .
docker run --rm app:single
```

### 2. Dockerfile.multi

```sh
docker build -f Dockerfile.multi -t app:multi .
docker run --rm app:multi
``` 

### Output: Dockerfile
```sh
docker build -f Dockerfile -t app:single .
docker run --rm app:single
[+] Building 1.3s (10/10) FINISHED        docker:default
 => [internal] load build definition from Dockerfi  0.0s
 => => transferring dockerfile: 191B                0.0s
 => [internal] load metadata for docker.io/library  1.1s
 => [internal] load .dockerignore                   0.0s
 => => transferring context: 2B                     0.0s
 => [1/5] FROM docker.io/library/python:3.13-slim@  0.0s
 => [internal] load build context                   0.0s
 => => transferring context: 91B                    0.0s
 => CACHED [2/5] WORKDIR /app                       0.0s
 => CACHED [3/5] COPY requirements.txt .            0.0s
 => CACHED [4/5] RUN pip install --no-cache-dir -r  0.0s
 => CACHED [5/5] COPY app/ .                        0.0s
 => exporting to image                              0.0s
 => => exporting layers                             0.0s
 => => writing image sha256:116ebfb3e9ffe971cbab61  0.0s
 => => naming to docker.io/library/app:single       0.0s
DataFrame:
        name  age
0  Squidward   14
1        Bob   10
2     Patric    8
```

### Output: Dockerfile.multi
```sh
docker build -f Dockerfile.multi -t app:multi .
docker run --rm app:multi
[+] Building 0.7s (12/12) FINISHED        docker:default
 => [internal] load build definition from Dockerfi  0.0s
 => => transferring dockerfile: 329B                0.0s
 => [internal] load metadata for docker.io/library  0.4s
 => [internal] load .dockerignore                   0.0s
 => => transferring context: 2B                     0.0s
 => [internal] load build context                   0.0s
 => => transferring context: 91B                    0.0s
 => [builder 1/4] FROM docker.io/library/python:3.  0.0s
 => CACHED [stage-1 2/4] WORKDIR /app               0.0s
 => CACHED [builder 2/4] WORKDIR /install           0.0s
 => CACHED [builder 3/4] COPY requirements.txt .    0.0s
 => CACHED [builder 4/4] RUN pip install --prefix=  0.0s
 => CACHED [stage-1 3/4] COPY --from=builder /inst  0.0s
 => CACHED [stage-1 4/4] COPY app/ .                0.0s
 => exporting to image                              0.0s
 => => exporting layers                             0.0s
 => => writing image sha256:aaa8f3f186b6b460675e3f  0.0s
 => => naming to docker.io/library/app:multi        0.0s
DataFrame:
        name  age
0  Squidward   14
1        Bob   10
2     Patric    8
```
