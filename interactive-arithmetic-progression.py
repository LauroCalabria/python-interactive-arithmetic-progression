#Melhorando a PA
t1=int(input('Digite o primeiro termo da PA: '))
r=int(input('Digite a razão da PA: '))
termo = t1
c=1
total = 0
mais =10
while mais != 0:
    total = total + mais
    while c <= total:
        print('{} '.format(termo), end='')
        termo += r
        c += 1
    print(' ')
    mais = int(input('Quantos termos você quer mostrar a mais? '))
print('PA finalizada com {} termos mostrados.'.format(total))
