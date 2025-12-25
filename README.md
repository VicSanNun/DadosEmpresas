### Init

python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt

### To run local

uvicorn main:app --reload

or

python3 -m pip install "fastapi[standard]"

python3 -m fastapi dev main.py


### To run the Dockerfile
docker build -t fastapi-app .

docker run -p 8000:8000 fastapi-app

### To run the docker-compose

docker compose down -v --remove-orphans
docker compose build --no-cache
docker compose up --force-recreate

or

docker compose down -v --remove-orphans && docker compose build --no-cache && docker compose up --force-recreate


