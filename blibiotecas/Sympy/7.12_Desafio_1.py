import sympy as sp

sp.init_printing()

theta,phi = sp.symbols(['theta','phi'])

r = 10
x = r*sp.sin(phi)*sp.cos(theta)
y = r*sp.sin(phi)*sp.sin(theta)
z = r*sp.cos(phi)

sigma = sp.Matrix([x,y,z])

dsigmadphi = sp.diff(sigma,phi)
# sp.pprint(dsigma)
# print('-'*30)
dsimgmatheta = sp.diff(sigma,theta)
# sp.pprint(dsimgmatheta)

i,j,k = sp.symbols(['i','j','k'])

mult_vet = sp.Matrix([[i,j,k],
                      [dsigmadphi[0],dsigmadphi[1],dsigmadphi[2]],
                      [dsimgmatheta[0],dsimgmatheta[1],dsimgmatheta[2]]]).det()

# sp.pprint(mult_vet)

fi = 100*sp.sin(phi)**2*sp.cos(theta)
fj = 100*sp.sin(phi)**2*sp.sin(theta)
fk = 100*sp.sin(phi)*sp.sin(theta)**2*sp.cos(phi) + 100*sp.sin(phi)*sp.cos(phi)*sp.cos(theta)**2

norma_vet = sp.sqrt(fi**2 + fj**2 + fk**2)
norma_vet = sp.simplify(norma_vet)
# sp.pprint(norma_vet)

area_sigma = sp.integrate(norma_vet,(phi,0,sp.pi/2),(theta,0,2*sp.pi))

sp.pprint(area_sigma)