from local_markers import P
P1=P(8,1).all_coeffs()[::-1]; P2=P(8,2).all_coeffs()[::-1]
print("P_8,1:",P1); print("P_8,2:",P2)
V=-4*P1[1]-22*P1[2]-7*P1[3]-35*P2[1]+13*P2[2]-14*P2[3]
print("V_8 =",V," mod 73 =",V%73)
