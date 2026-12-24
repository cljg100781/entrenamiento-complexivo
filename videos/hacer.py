import sys,importlib,time,pickle,os
import motor
m=importlib.import_module(sys.argv[1]);modo=sys.argv[2];ids=sys.argv[3:]
os.makedirs('salida',exist_ok=True)
for L in m.D:
    if ids and L['id'][0] not in ids:continue
    f=f"salida/{sys.argv[1]}-{L['id']}.pkl"
    if modo=='muestra':
        P=motor.prepara(L);pickle.dump(P,open(f,'wb'));motor.muestra(L,P,f"salida/m{L['id'][0]}.png")
        t=time.time();c={};[motor.dibuja(L,P[0],P[2],0,i/30,c) for i in range(10)];print(L['id'],round(P[2][-1],1),'s', round((time.time()-t)*100),'ms/cuadro',flush=True)
    else:
        P=pickle.load(open(f,'rb'));t=time.time();motor.rinde(L,P,f"salida/{sys.argv[1]}-{L['id']}.mp4");print(L['id'],round(time.time()-t),'s',flush=True)
