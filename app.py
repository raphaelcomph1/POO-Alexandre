from aluno import Aluno
from disciplina import Discplina
#criar um aluno 

raphael = Aluno('Raphael', '563567', 'Engenharia de Software')

raphael_nome = raphael.get_nome()
print(raphael_nome)

Modelagem_linear = Discplina('Modelage Linear', 'Prof. Alexandre Russi')
calculo = Discplina('Calculo Diferencial Integral', 'Prof. Erick')

#matricular 
raphael.matricular(Modelagem_linear)
raphael.matricular(calculo)

#adicionar notas

raphael.add_nota(calculo, 87)
raphael.add_nota(calculo, 7)
raphael.add_nota(Modelagem_linear, 7)
raphael.add_nota(Modelagem_linear, 7)

raphael.exibir_boletim()