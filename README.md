# N8N

A simple automation tool.

## DB connection (optional)
```bash
# Connect to Superset's PostgreSQL
docker exec -it superset_postgres psql -U superset -d superset

# Create n8n database
CREATE DATABASE n8n;

# Verify
\l

# Exit
\q
```


## Start n8n
docker compose up -d

## Check logs
docker logs n8n_app -f

## Check database connection
docker exec -it n8n_app nc -zv superset_postgres 5432

## Visit Me
> http://localhost:5678/setup
