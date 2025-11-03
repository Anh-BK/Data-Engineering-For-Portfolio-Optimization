 #### Setup

 #### Execution
 
  1. The image was built but only on the first time (it was necessary to rebuilt in case of changes of DockerFile):
     ```shell
     docker compose -f ./docker-compose.local-executor.yaml build
     ```

 2. Start all components
   ```shell
   docker compose -f ./docker-compose.local-executor.yaml up
   ```

 3. Only start DB:
    ```shell
    docker compose -f ./docker-compose.local-executor.yaml up postgres -d
    ```

 4. Login to Airflow web UI on `localhost:8080` with default creds: `airflow/airflow`

![img.png](img.png)

 5. Run my DAGs on the Web Console.

 6. In case of need I changed the Python file with the DAG and the changes are applied in the Airflow GUI in seconds.

 

At the end of the process I just shut down the container/s:
   ```bash
   docker compose -f ./docker-compose.local-executor.yaml down
   ```


