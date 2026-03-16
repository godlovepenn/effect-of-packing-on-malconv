#!/usr/bin/python3
""" Determining  if packed upx file is malicious, then proceeding to unpack UPX file,
then calculating md5 hash and storing file name and hash in a csv file
"""

import shlex, subprocess
import sys
import os
from pathlib import Path
import hashlib
import csv
from virus_total_apis import PublicApi
import time


def isFileMalicious(file):
    try:
        api_key = os.environ.get("VT_API_KEY", "")  # Set VT_API_KEY environment variable
        vT = PublicApi(api_key)
        malware_md5 = str(file).split('/')[-1].split('.')[0]
        response = vT.get_file_report(malware_md5)
        rsp_code = (response['results'])['response_code']
        if rsp_code == 0:
            print(f'Hash {malware_md5} not found on VT')

        else:
            rsp_type = "lookup"
            results = response['results']
            hits = results['positives']
            if hits > 15:
                return True
            else:
                return False
    except Exception as e:
        print(f"Exception occurred {e}")


def unpack_goodware_upx():
    malware_dir = Path('/home/ubuntu/Downloads/final2/datasets/new-packed-lab/samples3/upx/packed')
    unpack_upx_dir = Path('/home/ubuntu/upxunpacked')
    # upx_dir.mkdir(exist_ok=True)
    count = 0
    vt_count = 0

    for file in malware_dir.iterdir():
        if isFileMalicious(file):

            # print(str(file))
            fl = str(file).split('/')[-1]
            purefl = fl.split('.')[0]
            print("-" * 15)
            command = f'upx -d {str(file)} -o {unpack_upx_dir}/{purefl}_unpacked.bin'
            print(command)
            args = shlex.split(command)
            output = subprocess.run(args, capture_output=True)
            print(f"Output: {output.stdout.decode('utf-8')}")
            print("-" * 15)
            count += 1
            vt_count +=1
            if vt_count % 3 == 0:
                time.sleep(65)
            if count >= 4:
                break

        else:
            vt_count += 1
            if vt_count % 3 == 0:
                time.sleep(65)
            continue

    upx_malware_listdir = []
    # Iterating packed goodware files, creating MD5 hash, and appending and item to upx_goodware_listdir
    for file in unpack_upx_dir.iterdir():
        fl = str(file).split('/')[-1]
        with open(file, "rb") as f:
            file_hash = hashlib.md5()
            while True:
                chunk = f.read(8192)
                if not chunk:
                    break
                file_hash.update(chunk)
        # print(type(file_hash.hexdigest()))
        item = {'filename': fl, 'MD5hash': file_hash.hexdigest()}
        upx_malware_listdir.append(item)

    with open('unpacked_malware.csv', 'w') as unpacked_malware_csv:
        fields = ['filename', 'MD5hash']
        output_writer = csv.DictWriter(unpacked_malware_csv, fieldnames=fields)

        output_writer.writeheader()
        for item in upx_malware_listdir:
            output_writer.writerow(item)


unpack_goodware_upx()
