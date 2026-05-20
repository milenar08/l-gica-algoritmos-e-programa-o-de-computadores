saida = ''

def adicao(x, y):
    return x + y
    

def subracao(x, y):
    return x - y

def multiplicacao(x, y):
    return x * y

def divisao(x, y):
    if y == 0:
        print('Não foi possível realizar a divisão por 0')
    else:
        return x / y
    
def calculadora(num1, num2, op):
    
    if op == '+' or op.lower() == 'adicao':
        resultado = adicao(num1, num2)
    elif op == '-' or op.lower() == 'subracao':
        resultado = subracao(num1, num2)
    elif op == '*' or op.lower() == 'multiplicacao':
        resultado = multiplicacao(num1, num2)
    elif op == '/' or op.lower() == 'divisao':
        resultado = divisao(num1, num2)
    else:
        print('Operação não reconhecida.')
        exit()
        """ 
        Tem problema eu ter adicionado essa parte? é só uma das 'proteções' contra
        erros do usuário que esse programa precisa ter.
        """
    
    return(resultado)

while saida.lower() != 'n':
    num1 = int(input('Digite o primeiro número: '))
    num2 = int(input('Digite o segundo número: '))
    op = input('Digite a operação: ')

    resultado = calculadora(num1, num2, op)
    print(f'Resultado da operação: {resultado}')
    saida = input('Você gostaria de continuar? (S/N) ')
