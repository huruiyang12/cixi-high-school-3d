from textures import *
a=tex('158_001',[[1236,502],[1375,502],[1375,641],[1236,641]],256,256)
save('lily',a*.79)
a=tex('158_001',[[519,710],[599,710],[599,791],[519,791]],192,192)
b,g,r=cv2.split(a.astype('f')); alpha=np.clip((r-g-2)*7,0,255)
alpha[(r>207)&(g>192)&(b>185)]=255
save('bloom',np.dstack([a*.95,cv2.GaussianBlur(alpha,(3,3),.55)]))
im=cv2.imread('work/tex/leaves.png',-1);b,g,r,_=cv2.split(im.astype('f'));im[:,:,3]=np.uint8(im[:,:,3]*np.clip((g-b-3)/12,0,1))
save('leaves',im)
a=tex('145_010',[[559,539],[582,539],[582,578],[559,578]],124,83)
save('groove',np.tile(a,(6,1,1)))
save('entry',tex('145_000',[[634,740],[990,740],[1009,890],[567,890]],1024,512))
save('hedgerow',tex('145_058',[[241,502],[563,502],[563,532],[241,532]],776,82))
save('cascade',tex('145_058',[[403,613],[925,613],[925,651],[403,651]],1170,103))
# inscription on sports hall, using the legible part of the wider view
save('sky',tex('145_010',[[384,3],[1216,3],[1216,170],[384,170]],1700,408))
