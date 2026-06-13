#!/bin/bash

DATE=$(date +%F-%H-%M)
BACKUP_ROOT="/opt/odoo-backup"
BACKUP_DIR="$BACKUP_ROOT/$DATE"
mkdir -p $BACKUP_DIR

# PostgreSQL dump 
docker exec -e PGPASSWORD=jwns jwns-odoo-db-1 pg_dump -Fc -U jwns -d jwns > $BACKUP_DIR/db.sql

# Odoo filestore backup
docker cp jwns-odoo-app-1:/var/lib/odoo/filestore $BACKUP_DIR/filestore

# Compress
tar -czf "$BACKUP_ROOT/odoo-$DATE.tar.gz" -C "$BACKUP_DIR" .

# Cleanup temp folder
sudo rm -rf $BACKUP_DIR

# Upload to Google Drive
rclone copy $BACKUP_ROOT gdrive:odoo-backup

# Delete local backups older than 7 days
find $BACKUP_ROOT -name "*.tar.gz" -mtime +7 -delete
