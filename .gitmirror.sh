#!/bin/bash
# Git bidirectional mirror synchronization script
# Syncs between GitHub and GitLab for Mr. Momo Contact Search Tool

set -e

REPO_DIR="/home/bender/Descargas/paginas_amarillas_mrmomo"
LOG_FILE="$REPO_DIR/mirror_sync.log"

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Starting mirror sync" >> "$LOG_FILE"

cd "$REPO_DIR" || exit 1

# Pull from both remotes
echo "[$(date '+%Y-%m-%d %H:%M:%S')] Pulling from GitHub..." >> "$LOG_FILE"
git pull origin master 2>&1 | tail -1 >> "$LOG_FILE"

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Pulling from GitLab..." >> "$LOG_FILE"
git pull gitlab master 2>&1 | tail -1 >> "$LOG_FILE"

# Push to both remotes (force if needed for mirror)
echo "[$(date '+%Y-%m-%d %H:%M:%S')] Pushing to GitHub..." >> "$LOG_FILE"
git push origin master 2>&1 | tail -1 >> "$LOG_FILE"

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Pushing to GitLab..." >> "$LOG_FILE"
git push gitlab master 2>&1 | tail -1 >> "$LOG_FILE"

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Mirror sync completed" >> "$LOG_FILE"