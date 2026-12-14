from pathlib import Path
import os
SONG=Path(os.environ.get("CIXI_SONG",str(Path.home()/'Downloads/560f_550c_055c_ae92b86582bf3125ea4a2672f7826fa0.m4a')))
if not SONG.exists(): SONG=Path('慈中漫游/慈溪中学校歌.m4a')
