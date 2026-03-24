from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from app_estudantes.views import EstudanteViewSet
from app_cursos.views import CursoViewSet
from app_matriculas.views import MatriculaViewSet

router = DefaultRouter()
router.register(r'estudantes', EstudanteViewSet)
router.register(r'cursos', CursoViewSet)
router.register(r'matriculas', MatriculaViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
