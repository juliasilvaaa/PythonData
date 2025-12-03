# Expressões Logicas 
# Compostas de operandos e operadores lógicos


# Operandos Lógicos
# Elementos que são comparados ou avaliados em uma expressão logica e vão retornar True ou False

nota1 = 6
nota2 = 5
nota3 = 10
media = (nota1 + nota2 + nota3) / 3

if media >= 6.0:
  print('Aprovado(a)')
elif 6.0 > media >= 4.0:
  print('Recuperação')
else:
  print('Reprovado(a)')


# Operadores Lógicos (and, or e not) - Simbolos ou palavras chaves usadas paa combinar operandos em uma unica expressao

# Multipla Atribuição (Duas variáveis iguais)
t1 = t2 = True
f1 = f2 = False

# AND - Retorna verdadeiro quando há duas entradas true/verdadeiras

if t1 and t2:   # Se trocarmos o 't2' para f2 - Retornará falso
  print('verdadeiro')
else:
  print('falso')


# OR - Condição 'OU' - Dada como falsa apenas quando as entradas forem falsas 
# (No caso de uma ou duas verdadeiras, será dada como verdadeira também)

if f1 and f2:    # Se trocarmos o 'f1' para t1 - Retornará verdadeira 
  print('verdadeiro')
else:
  print('falso')


# NOT - Inverte resultado booleano
if not f1:  # Resultado verdadeiro  | Se trocarmos para t1 - retornará falso
  print('expressão verdadeira')
else:
  print('expressão falsa')


# IN - Verificar se determinado elemento está contido em um conjunto de elementos
# Exemplo: verificar se tal nome está contido em um texto

alunos = 'Maria, Nicolas, Eduarda, Gabriela, Fernanda'

# Verificar seguintes nomes
nome_1 = 'Julia'
nome_2 = 'Gabriela'

if nome_2 in alunos:  # Se trocarmos para nome 1 - retornará falso
  print(f'O nome {nome_2} está na lista')
else:
  print(f'O nome {nome_2} não está na lista')