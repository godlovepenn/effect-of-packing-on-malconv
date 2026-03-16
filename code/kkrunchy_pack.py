#!/usr/bin/python3
"""Packing software using kkrunchy, then calculating md5 hash and storing file name and hash in a csv file"""
import shlex, subprocess
import sys
from pathlib import Path
import hashlib
import csv


def pack_goodware_kkrunchy():
    goodware_dir = Path('C:/') / "Goodware"
    kkrunchy_dir = Path('C:/') / "Goodware_kkrunchy"
    kkrunchy_dir.mkdir(exist_ok=True)
    # count = 0

    for file in goodware_dir.iterdir():
        # print(str(file))
        fl = str(file).split('\\')[-1]
        purefl = fl.split('.')[0]
        # print(fl)
        print(f"Attempting to pack {fl}")
        print("-" * 15)
        # command = f'/mnt/c/Goodware_UPX/upx.exe -o {purefl}_upx.exe {goodware_dir}/{fl}'
        command = f'kkrunchy --out {kkrunchy_dir}/{purefl}_kkrunchy.exe --best {goodware_dir}/{fl}'
        # print(command)
        args = shlex.split(command, posix="win" not in sys.platform)
        # print(args)
        output = subprocess.run(args, capture_output=True)
        print(f"Output: {output.stdout.decode('utf-8')}")
        print("-" * 15)

    upx_goodware_listdir = []
    """Iterating packed goodware files, creating MD5 hash, and appending and item to upx_goodware_listdir"""
    for file in kkrunchy_dir.iterdir():
        fl = str(file).split('/')[-1]
        with open(file, "rb") as f:
            file_hash = hashlib.md5()
            while chunk := f.read(8192):
                file_hash.update(chunk)
        # print(type(file_hash.hexdigest()))
        item = {'filename': fl, 'MD5hash': file_hash.hexdigest()}
        upx_goodware_listdir.append(item)

    with open('kkrunchy_goodware.csv', 'w') as kkrunchy_goodware_csv:
        fields = ['filename', 'MD5hash']
        output_writer = csv.DictWriter(kkrunchy_goodware_csv, fieldnames=fields)

        output_writer.writeheader()
        for item in upx_goodware_listdir:
            output_writer.writerow(item)


pack_goodware_kkrunchy()
