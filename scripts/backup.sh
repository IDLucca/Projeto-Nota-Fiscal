#!/bin/bash

# Script de backup automático para o Sistema de Nota Fiscal
# Executado diariamente às 2h da manhã

# Configurações
BACKUP_DIR="/backups"
DB_NAME="nf_system"
DB_USER="nf_user"
DB_HOST="postgres"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="nf_system_backup_${DATE}.sql"
RETENTION_DAYS=30

# Criar diretório de backup se não existir
mkdir -p $BACKUP_DIR

# Log de início
echo "[$(date)] Iniciando backup do sistema..." >> $BACKUP_DIR/backup.log

# Backup do banco de dados
echo "[$(date)] Fazendo backup do banco de dados..." >> $BACKUP_DIR/backup.log
if pg_dump -h $DB_HOST -U $DB_USER -d $DB_NAME > $BACKUP_DIR/$BACKUP_FILE 2>> $BACKUP_DIR/backup.log; then
    echo "[$(date)] Backup do banco concluído: $BACKUP_FILE" >> $BACKUP_DIR/backup.log
    
    # Comprimir backup
    gzip $BACKUP_DIR/$BACKUP_FILE
    echo "[$(date)] Backup comprimido: $BACKUP_FILE.gz" >> $BACKUP_DIR/backup.log
    
    # Verificar tamanho do backup
    BACKUP_SIZE=$(du -h $BACKUP_DIR/$BACKUP_FILE.gz | cut -f1)
    echo "[$(date)] Tamanho do backup: $BACKUP_SIZE" >> $BACKUP_DIR/backup.log
else
    echo "[$(date)] ERRO: Falha no backup do banco de dados" >> $BACKUP_DIR/backup.log
    exit 1
fi

# Backup dos arquivos (PDFs e XMLs)
echo "[$(date)] Fazendo backup dos arquivos..." >> $BACKUP_DIR/backup.log
if tar -czf $BACKUP_DIR/files_backup_${DATE}.tar.gz -C /app pdfs xmls 2>> $BACKUP_DIR/backup.log; then
    echo "[$(date)] Backup de arquivos concluído: files_backup_${DATE}.tar.gz" >> $BACKUP_DIR/backup.log
else
    echo "[$(date)] AVISO: Falha no backup de arquivos" >> $BACKUP_DIR/backup.log
fi

# Limpar backups antigos
echo "[$(date)] Limpando backups antigos (mais de $RETENTION_DAYS dias)..." >> $BACKUP_DIR/backup.log
find $BACKUP_DIR -name "nf_system_backup_*.sql.gz" -mtime +$RETENTION_DAYS -delete 2>> $BACKUP_DIR/backup.log
find $BACKUP_DIR -name "files_backup_*.tar.gz" -mtime +$RETENTION_DAYS -delete 2>> $BACKUP_DIR/backup.log

# Verificar espaço em disco
DISK_USAGE=$(df -h $BACKUP_DIR | tail -1 | awk '{print $5}' | sed 's/%//')
echo "[$(date)] Uso do disco: ${DISK_USAGE}%" >> $BACKUP_DIR/backup.log

# Log de conclusão
echo "[$(date)] Backup concluído com sucesso!" >> $BACKUP_DIR/backup.log
echo "----------------------------------------" >> $BACKUP_DIR/backup.log
