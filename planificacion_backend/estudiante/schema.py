import graphene
from graphene_django.types import DjangoObjectType
from .models import Estudiante

class EstudianteType(DjangoObjectType):
    class Meta:
        model = Estudiante
        fields = ("id", "nombre", "registro", "carrera", "correo", "telefono", "estado")

class CreateEstudiante(graphene.Mutation):
    class Arguments:
        nombre = graphene.String(required=True)
        registro = graphene.Int(required=True)
        carrera = graphene.String(required=True)
        correo = graphene.String(required=True)
        telefono = graphene.String()
        estado = graphene.String()

    estudiante = graphene.Field(EstudianteType)

    def mutate(self, info, nombre, registro, carrera, correo, telefono=None, estado="Activo"):
        estudiante = Estudiante.objects.create(
            nombre=nombre,
            registro=registro,
            carrera=carrera,
            correo=correo,
            telefono=telefono,
            estado=estado
        )
        return CreateEstudiante(estudiante=estudiante)

class UpdateEstudiante(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        nombre = graphene.String(required=True)
        registro = graphene.Int(required=True)
        carrera = graphene.String(required=True)
        correo = graphene.String(required=True)
        telefono = graphene.String()
        estado = graphene.String()

    estudiante = graphene.Field(EstudianteType)

    def mutate(self, info, id, nombre, registro, carrera, correo, telefono=None, estado="Activo"):
        estudiante = Estudiante.objects.get(pk=id)
        estudiante.nombre = nombre
        estudiante.registro = registro
        estudiante.carrera = carrera
        estudiante.correo = correo
        estudiante.telefono = telefono
        estudiante.estado = estado
        estudiante.save()
        return UpdateEstudiante(estudiante=estudiante)

class DeleteEstudiante(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        estudiante = Estudiante.objects.get(pk=id)
        estudiante.delete()
        return DeleteEstudiante(ok=True)

class Query(graphene.ObjectType):
    all_estudiantes = graphene.List(EstudianteType)
    estudiante = graphene.Field(EstudianteType, id=graphene.ID(required=True))  # ✅ extra query

    def resolve_all_estudiantes(root, info):
        return Estudiante.objects.all()

    def resolve_estudiante(root, info, id):
        return Estudiante.objects.get(pk=id)

class Mutation(graphene.ObjectType):
    create_estudiante = CreateEstudiante.Field()
    update_estudiante = UpdateEstudiante.Field()
    delete_estudiante = DeleteEstudiante.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)
