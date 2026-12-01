saldo = 1000
saldo_atual = saldo
try:
    saque = float(input('Informe o valor do saque: '))

    if saque < 10:
        print('Valor abaixo do mínimo')
    elif saque > saldo:
        print('Saldo insuficiente')

    else:
        saldo_atual = saldo - saque
        print('Saque realizado')

except ValueError:
    print('Valor inválido')

finally:
    print('Saldo atual: R$ ', saldo_atual)
    print('Operação encerrada')




# try = Tenta executar o código.
# float = Permite receber números decimais.
# input =  Solicita uma informação ao usuário.
# if = Se uma condição for verdadeira.
# elif = Verifica outra condição.
# else = Caso contrário.
# except = Trata o erro.
# ValueError = Erro de valor, como digitar letras no lugar de números.
# finally = Executa sempre, mesmo que ocorra um erro.
# print = Mostra a informação na tela.

# Primeiro = Defini o saldo inicial
# Solicitei ao usuário o valor que deseja sacar. 
# Utilizei o if para verificar se o valor é menor que dez reais, 
# elif para verificar se é maior que o saldo disponível 
# else para realizar o saque. 
# except para tratar valores inválidos
# finally para sempre apresentar o saldo atual e informar que a operação foi encerrada.”
