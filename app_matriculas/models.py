from django.db import models
from app_estudantes.models import Estudante
from app_cursos.models import Curso

class Matricula(models.Model):
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    data_matricula = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.estudante} - {self.curso}"