"""Atomic local recall snapshots with one reversible generation per feed."""
import argparse
import fcntl
import hashlib
import json
import os
import tempfile
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'src/data'
FEEDS = {'board': 'cpsc_recalls.json', 'finder': 'power_bank_notices.json',
         'kev': 'cisa_kev.json', 'companies': 'hardware_companies.json'}


def sha(content):
    return hashlib.sha256(content).hexdigest()


def atomic(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        pending = Path(tmp.name)
        try:
            tmp.write(content)
            tmp.flush()
            os.fsync(tmp.fileno())
            os.fchmod(tmp.fileno(), 0o644)
            os.replace(pending, path)
        finally:
            pending.unlink(missing_ok=True)


def replace(path, content=None, *, restore=False, validate=None):
    """Lock across validation, backup and replacement. Never refresh a timestamp on restore."""
    path = Path(path)
    backup = path.parent / '.recall-backups'
    backup.mkdir(exist_ok=True)
    with (backup / (path.name+'.lock')).open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        current = path.read_bytes() if path.exists() else None
        # A failed write must leave the backup for the still-active generation intact.
        def slot(data):
            return backup / (path.name+'.'+sha(data))
        if restore:
            if not current or not slot(current).is_file():
                raise ValueError('No rollback for this exact snapshot')
            checksum, content = slot(current).read_bytes().split(b'\n',1)
            if checksum.decode() != sha(content):
                raise ValueError('Invalid backup checksum')
        if not isinstance(json.loads(content),dict):
            raise ValueError('Invalid snapshot')
        if current == content:
            return
        if current is not None:
            if validate and not restore:
                validate(json.loads(current),json.loads(content))
            atomic(slot(content),sha(current).encode()+b'\n'+current)
        atomic(path, content)
        for previous in backup.glob(path.name+'.'+'[0-9a-f]'*64):
            if previous != slot(content):
                previous.unlink(missing_ok=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Restore the previous local snapshot for one data feed.')
    parser.add_argument('--rollback',required=True,choices=FEEDS)
    args = parser.parse_args()
    replace(DATA / FEEDS[args.rollback],restore=True)
