"""Reassemble a downloaded GitHub release into a new offline campus folder."""
import argparse
import hashlib
from pathlib import Path
import shutil
import zipfile

def main():
    p = argparse.ArgumentParser(description='核对五个下载文件并还原完整的慈中漫游目录')
    p.add_argument('downloads', type=Path, help='含五个 Release 附件的目录')
    p.add_argument('destination', type=Path, nargs='?', default=Path('慈中漫游-完整包'), help='新的目标目录')
    args = p.parse_args()
    root = args.destination.resolve()
    if root.exists():
        p.error('目标目录已存在，请指定新的目录')
    manifest = Path(__file__).with_name('SHA256SUMS').read_text().splitlines()
    for line in manifest:
        expected, name = line.split('  ', 1)
        src = args.downloads / name
        if not src.is_file():
            p.error(f'缺少 {name}')
        h = hashlib.sha256()
        with src.open('rb') as f:
            for block in iter(lambda: f.read(1024*1024), b''):
                h.update(block)
        if h.hexdigest() != expected:
            p.error(f'文件校验不符，请重新下载 {name}')
    root.mkdir(parents=True)
    for name in ('cixi-tour.zip','cixi-review.zip'):
        with zipfile.ZipFile(args.downloads / name) as z:
            for info in z.infolist():
                target = (root / info.filename).resolve()
                if root not in target.parents or target.exists():
                    p.error(f'无效或重复的路径 {info.filename}')
                z.extract(info,root)
    for name,dest in [('cixi-anthem.mp4','慈溪中学校歌.mp4'),
                      ('cixi-campus.glb','慈溪中学.glb'),
                      ('cixi-project.zip','建模资料/制作工程.zip')]:
        shutil.copyfile(args.downloads / name, root / dest)
    print('完成，请打开', root/'打开校园.html')

if __name__=='__main__':
    main()
