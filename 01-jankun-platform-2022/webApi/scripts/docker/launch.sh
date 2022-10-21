echo "COPYING api sources"
mkdir docker/api/src
cp -r scripts docker/api/src
cp -r src docker/api/src
cp -r requirements.txt docker/api/src

sudo systemctl stop mysql
echo "COPYING database schemas"
cp sql/create.sql docker/db/docker-entrypoint-initdb.d

cd docker;
sudo docker-compose build &&
sudo docker-compose down &&
sudo docker-compose up
