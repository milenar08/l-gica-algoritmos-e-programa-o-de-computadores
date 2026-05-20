# tempoExperiencia = 5
# tempoExperiencia = 1
tempoExperiencia = 3

if tempoExperiencia < 2:
    print('Nível de conhecimento júnior.')
elif tempoExperiencia > 2 and tempoExperiencia < 5:
    print('Nível de conhecimento pleno.')
else:
    print('Nível de conhecimento sênior.')

""" 
Só uma duvida, para pleno funcionamento desse não seria necessário no primeiro elif colocar >= e <= ? 
por que da forma que está, se você simula com 2 anos de expericência, o resultado obtido será 
'Nível de conhecimento sênior.', sendo que na teoria o correto seria o 'Nível de conhecimento pleno.'
"""

