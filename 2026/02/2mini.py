with open('input.txt')as D:B=D.read().strip()
A='roygbv'
def C(seq):
	B=C=0
	for D in seq:
		if D in A:E=A.index(D);B+=(E-C-1)%6+1;C=E
	return B
print(C(B),C(sorted((B for B in B if B in A),key=lambda c:-A.index(c)%6)))