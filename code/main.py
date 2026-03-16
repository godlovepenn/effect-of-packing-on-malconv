import csv
from pathlib import Path
from shutil import copy2
import hashlib
""" Copying benign files from a fresh installation of Windows 7, 32 bit """

"""Generating goodware and returning a list containing benign files and hashes"""
def gen_goodware():
    goodware_dir = Path('/mnt/c') / "Goodware"
    goodware_dir.mkdir(exist_ok=True)
    #system_pth = Path('/mnt/c/windows/system32')
    system_pth = Path('/mnt/c/32')
    count = 0

    """Copying 100 benign files"""
    for file in system_pth.rglob("*.exe"):
        # fl = str(file)
        # fl = fl.split('/')[-1]
        try:
            copy2(file, goodware_dir)
        except PermissionError:  # file has already been copied to destination directory
            # print(f"{fl} already exists in {goodware_dir}")
            pass

        count += 1
        if count == 1000:  # copying only 1000 benign files from C:\Windows\System32
            break

    goodware_listdir = []  # List of dictionaries in format {filename: '<filename>', MD5hash: '<hash>'}

    """Iterating goodware files, creating MD5 hash, and appending and item to goodware_listdir"""
    for file in goodware_dir.iterdir():
        fl = str(file).split('/')[-1]
        with open(file, "rb") as f:
            file_hash = hashlib.md5()
            while chunk := f.read(8192):
                file_hash.update(chunk)
        # print(type(file_hash.hexdigest()))
        item = {'filename': fl, 'MD5hash': file_hash.hexdigest()}
        goodware_listdir.append(item)
        # print(f"The file {file} has MD5 hash {file_hash.hexdigest()}")

    # print(goodware_listdir[:4])

    return goodware_listdir


def gen_csv(lst):
    with open('goodware.csv', 'w') as goodware_csv:
        fields = ['filename', 'MD5hash']
        output_writer = csv.DictWriter(goodware_csv, fieldnames=fields)

        output_writer.writeheader()
        for item in lst:
            output_writer.writerow(item)


if __name__ == '__main__':
    gen_csv(gen_goodware())
