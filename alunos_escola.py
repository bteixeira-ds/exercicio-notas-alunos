print("*** CONSULTE SUA NOTA ***")

class Aluno:
    def __init__(self, nome, nota1, nota2, nota3):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
    
    def media(self):
        return (self.nota1 + self.nota2 + self.nota3) / 3
    
alunos = [
    Aluno("Beatriz de Sousa", 9.8, 7.4, 8.5),
    Aluno("Lucas de Sá", 6.4, 7.3, 4.5),
    Aluno("Breno Gael", 8.5, 9.8, 9.6)
]

nome_aluno = input("Insira seu nome completo: ")

if nome_aluno == alunos[0].nome:
    total = ((alunos[0].nota1 + alunos[0].nota2 + alunos[0].nota3)/3)
    print(alunos[0].nome, "- Nota Final:", total)

elif nome_aluno == alunos[1].nome:
    total = ((alunos[1].nota1 + alunos[1].nota2 + alunos[1].nota3)/3)
    print(alunos[1].nome, "- Nota Final:", total)
    
elif nome_aluno == alunos[2].nome:
    total = ((alunos[2].nota1 + alunos[2].nota2 + alunos[2].nota3)/3)
    print(alunos[2].nome, "- Nota Final:", total)
    
else:
    print("Cadastro não encontrado.")