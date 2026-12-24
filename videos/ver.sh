python3 hacer.py $1 muestra 2>&1 | tail -12 && python3 -c "
import cv2,numpy as np
a=[cv2.imread(f'salida/m{i}.png') for i in range(1,6)];w=max(x.shape[1] for x in a)
a=[cv2.copyMakeBorder(x,0,0,0,w-x.shape[1],0) for x in a]
cv2.imwrite('salida/ma.png',np.vstack(a[:3]));cv2.imwrite('salida/mb.png',np.vstack(a[3:]))"
