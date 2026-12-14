from PIL import Image,ImageDraw
import glob,sys
def contact(pattern,path):
 files=sorted(glob.glob(pattern))
 im=Image.new('RGB',(1440,((len(files)+2)//3)*270))
 for i,f in enumerate(files):
  thumb=Image.open(f).resize((480,270));im.paste(thumb,(i%3*480,i//3*270))
 if len(files):im.save(path,quality=91)
if __name__=='__main__':contact(sys.argv[1],sys.argv[2])
