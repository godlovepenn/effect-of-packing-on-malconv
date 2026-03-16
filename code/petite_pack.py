#!/usr/bin/python3
"""Packing software using petite, then calculating md5 hash and storing file name and hash in a csv file"""

import shlex, subprocess
import sys
from pathlib import Path
import hashlib
import csv


def pack_software_pt():
    goodware_dir = Path('C:/') / "Goodware"
    petite_dir = Path('C:/') / "Goodware_Petite"
    petite_dir.mkdir(exist_ok=True)
    # count = 0

    for file in goodware_dir.iterdir():
        # print(str(file))
        fl = str(file).split('\\')[-1]
        purefl = fl.split('.')[0]
        # print(fl)
        print(f"Attempting to pack {fl}")
        print("-" * 15)
        command = f'petite {goodware_dir}/{fl} -o{petite_dir}\{purefl}_petite.bin '
        # print(command)
        args = shlex.split(command, posix="win" not in sys.platform)
        # print(args)
        try:
            
            output = subprocess.run(args, capture_output=True, timeout=10)
            print(f"Output: {output.stdout.decode()}")
        except subprocess.TimeoutExpired:
            print("Took too long")
            continue
        print("-" * 15)

    software_listdir = []
    """Iterating packed goodware files, creating MD5 hash, and appending and item to upx_goodware_listdir"""
    for file in petite_dir.iterdir():
        fl = str(file).split('/')[-1]
        with open(file, "rb") as f:
            file_hash = hashlib.md5()
            while chunk := f.read(8192):
                file_hash.update(chunk)
        # print(type(file_hash.hexdigest()))
        item = {'filename': fl, 'MD5hash': file_hash.hexdigest()}
        software_listdir.append(item)

    with open('petite_malware.csv', 'w') as pt_software_csv:
        fields = ['filename', 'MD5hash']
        output_writer = csv.DictWriter(pt_software_csv, fieldnames=fields)

        output_writer.writeheader()
        for item in software_listdir:
            output_writer.writerow(item)


pack_software_pt()
