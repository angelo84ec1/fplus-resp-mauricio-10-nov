cd /home/ubuntu/code/franquicia-plus-fe/
rm -rf .next/
npm run build
sudo supervisorctl stop franquicia_plus_fe
sudo supervisorctl start franquicia_plus_fe
python3 /home/ubuntu/code/franquicia-plus-be/manage.py shell < /home/ubuntu/code/franquicia-plus-be/mlv.py
sudo supervisorctl stop franquicia_plus_be
sudo supervisorctl start franquicia_plus_be
