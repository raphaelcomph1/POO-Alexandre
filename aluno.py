from disciplina import Discplina


class Aluno:
    def __init__(self, nome, rm, curso):
        self.nome = nome
        self.rm = rm
        self.curso = curso 
        self.disciplinas = []           #lista de objstos do tipo Disciplina
        self.notas_por_disciplina = {}  #dic -> {nome_da_discplina: {xx,yy}, ...}
    
    def get_nome(self):
        return self.nome
    
    def matricular(self, disciplina: Discplina):
        self.disciplinas.append(disciplina)
        self.notas_por_disciplina.setdefault(disciplina.nome, [])

    def add_nota(self, disciplina:Discplina, nota: float):
        self.notas_por_disciplina[disciplina.nome].append(nota)

    def media_por_disciplina(self, discplina: Discplina) -> float:
        notas = self.notas_por_disciplina.get(discplina.nome)
        return sum(notas)/len(notas)










    def exibir_boletim(self):
        print(self.exibir_boletim)
        print(self.notas_por_disciplina)

        for disciplina in self.disciplinas:
            media = self.media_por_disciplina(disciplina)
            print(f'Media do aluno em {disciplina.nome}: {media}')