if [ -z $1 ] || [ -z $2 ]; then
    echo "Usage: $0 <db_user> <db_password>"
    exit 1
fi

mysql -u $1 -p$2 < sql/create.sql
