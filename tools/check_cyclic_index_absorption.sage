import json
R.<x>=ZZ[]
rows=[]
for m,A,N,p,q in [(5,1,91,7,13),(11,1,629,37,17)]:
    B=-3*A*m
    F=A*x^3+B*x^2-(B+3*A)*x+A
    K.<a>=NumberField(F)
    Dpoly=Integer(F.discriminant())
    Dfield=Integer(K.discriminant())
    index2=Dpoly//Dfield
    phi=m*m-m+1
    row={
        'N':N,'p':p,'q':q,'A':A,'B':B,'m':m,
        'phi6':phi,'gcd_phi6_N':gcd(phi,N),
        'polynomial':str(F),'Fm':Integer(F(m)),
        'D0':B*B+3*A*B+9*A*A,
        'poly_disc':Dpoly,'field_disc':Dfield,'index_squared':index2,
        'p_divides_index_squared':index2%p==0,
        'irreducible':bool(F.is_irreducible()),
    }
    if row['gcd_phi6_N'] not in (p,N):
        raise AssertionError(row)
    rows.append(row)
out={'schema':'cyclic-index-absorption-v1','rows':rows,
     'interpretation':'The hidden cyclotomic factor divides the square polynomial discriminant but is absorbed into field ramification in these fixtures; it need not divide the equation-order index.'}
path='/home/ubuntu/repos/integer-factoring/evidence/cyclic-index-absorption.json'
open(path,'w').write(json.dumps(out,indent=2,sort_keys=True,default=lambda z:int(z) if hasattr(z,'__int__') else str(z))+'\n')
print(json.dumps(out,indent=2,sort_keys=True,default=lambda z:int(z) if hasattr(z,'__int__') else str(z)))
