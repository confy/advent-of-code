with open('input.txt')as F:G=[A.strip()for A in F.readlines()]
A,B,C={},1,1
for D in G:A[D]=A.get(D,0)+1
E=sorted(A.items(),key=lambda x:x[1])
for((H,I),(J,I))in zip(E[-3:],E[:3]):B*=int(H);C*=int(J)
print(B,C)