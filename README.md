### Step 1: Run Airflow
```bash
    cd airlflow
    docker compose -f ./docker-compose.local-executor.yaml up -d
```

### Step 2: Run Minio
```bash
    cd minio
    docker compose up -d
```

### Step 3: Run spark
```bash
    cd spark
    docker compose up -d
```

### Step 4: Run app
```bash
    cd stock_service
    bash run.sh
```