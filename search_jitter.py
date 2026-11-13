"""Search every numeric column (8+ values) of the Source Data workbook for values equal to
(whole-number multiple of a step s) + b * draw, using the first 60,000 draws of MATLAB's default
stream (seed 5489), anchored on the first two values of each column. Prints a line for each column
and stream position where more than 70% of the values fit. Needs openpyxl and sources/.

Run:  python search_jitter.py [workbook.xlsx]       (output kept in screen/jitter_search_output.txt)
"""
import numpy as np, openpyxl, sys
path=sys.argv[1] if len(sys.argv)>1 else 'sources/41467_2024_47345_MOESM3_ESM.xlsx'
wb=openpyxl.load_workbook(path,data_only=True)
u=np.random.RandomState(5489).random_sample(60000)
combos=[(1,1),(1,0.5),(0.5,0.5),(0.1,0.1),(1,0.1),(0.2,0.2),(0.25,0.25),(2,1),(10,1),(0.01,0.01),(0.5,0.1),(1,0.01)]
for ws in wb:
    for col in ws.iter_cols():
        vals=[cell.value for cell in col if isinstance(cell.value,(int,float)) and not isinstance(cell.value,bool)]
        if len(vals)<8: continue
        x=np.array(vals,float); n=len(x)
        for start in (0,1):
            for b,s in combos:
                f=(x[start]-b*u)/s
                idx=np.where(np.abs(f-np.round(f))<1e-8)[0]
                for p in idx:
                    m=min(n-start,len(u)-p)
                    r=(x[start:start+m]-b*u[p:p+m])/s
                    ok=(np.abs(r-np.round(r))<1e-7).mean()
                    if ok>0.7: print(ws.title,col[0].column_letter,start,b,s,int(p),round(ok,3),n,flush=True)
print('done')
