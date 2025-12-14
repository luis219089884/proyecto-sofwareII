import graphene
from graphene_django.types import DjangoObjectType
from .models import Docente

class DocenteType(DjangoObjectType):
    class Meta:
        model = Docente
        fields = ("id", "nombre", "formacion", "curriculum", "experiencia", "publicaciones", "estado")

# Mutación para crear docente
class CreateDocente(graphene.Mutation):
    class Arguments:
        nombre = graphene.String(required=True)
        formacion = graphene.String()
        curriculum = graphene.String()
        experiencia = graphene.String()
        publicaciones = graphene.String()
        estado = graphene.String()

    docente = graphene.Field(DocenteType)

    def mutate(self, info, nombre, formacion=None, curriculum=None, experiencia=None, publicaciones=None, estado="Activo"):
        docente = Docente.objects.create(
            nombre=nombre,
            formacion=formacion,
            curriculum=curriculum,
            experiencia=experiencia,
            publicaciones=publicaciones,
            estado=estado
        )
        return CreateDocente(docente=docente)

# Mutación para actualizar docente
class UpdateDocente(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        nombre = graphene.String(required=True)
        formacion = graphene.String()
        curriculum = graphene.String()
        experiencia = graphene.String()
        publicaciones = graphene.String()
        estado = graphene.String()

    docente = graphene.Field(DocenteType)

    def mutate(self, info, id, nombre, formacion=None, curriculum=None, experiencia=None, publicaciones=None, estado="Activo"):
        docente = Docente.objects.get(pk=id)
        docente.nombre = nombre
        docente.formacion = formacion
        docente.curriculum = curriculum
        docente.experiencia = experiencia
        docente.publicaciones = publicaciones
        docente.estado = estado
        docente.save()
        return UpdateDocente(docente=docente)

# Mutación para eliminar docente
class DeleteDocente(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        docente = Docente.objects.get(pk=id)
        docente.delete()
        return DeleteDocente(ok=True)

# Consultas
class Query(graphene.ObjectType):
    all_docentes = graphene.List(DocenteType)
    docente = graphene.Field(DocenteType, id=graphene.ID(required=True))

    def resolve_all_docentes(root, info):
        return Docente.objects.all()

    def resolve_docente(root, info, id):
        return Docente.objects.get(pk=id)

# Mutaciones disponibles
class Mutation(graphene.ObjectType):
    create_docente = CreateDocente.Field()
    update_docente = UpdateDocente.Field()
    delete_docente = DeleteDocente.Field()
