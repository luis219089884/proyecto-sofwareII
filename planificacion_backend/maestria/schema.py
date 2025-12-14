import graphene
from graphene_django.types import DjangoObjectType
from .models import Maestria

class MaestriaType(DjangoObjectType):
    class Meta:
        model = Maestria
        fields = ("id", "nombre", "descripcion", "duracion_meses", "estado", "coordinador")

class CreateMaestria(graphene.Mutation):
    class Arguments:
        nombre = graphene.String(required=True)
        descripcion = graphene.String()
        duracion_meses = graphene.Int()
        estado = graphene.String()
        coordinador_id = graphene.Int()

    maestria = graphene.Field(MaestriaType)

    def mutate(self, info, nombre, descripcion=None, duracion_meses=0, estado="Activo", coordinador_id=None):
        maestria = Maestria.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            duracion_meses=duracion_meses,
            estado=estado,
            coordinador_id=coordinador_id
        )
        return CreateMaestria(maestria=maestria)

class UpdateMaestria(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        nombre = graphene.String()
        descripcion = graphene.String()
        duracion_meses = graphene.Int()
        estado = graphene.String()
        coordinador_id = graphene.Int()

    maestria = graphene.Field(MaestriaType)

    def mutate(self, info, id, nombre=None, descripcion=None, duracion_meses=None, estado=None, coordinador_id=None):
        maestria = Maestria.objects.get(pk=id)
        if nombre is not None:
            maestria.nombre = nombre
        if descripcion is not None:
            maestria.descripcion = descripcion
        if duracion_meses is not None:
            maestria.duracion_meses = duracion_meses
        if estado is not None:
            maestria.estado = estado
        if coordinador_id is not None:
            maestria.coordinador_id = coordinador_id
        maestria.save()
        return UpdateMaestria(maestria=maestria)

class DeleteMaestria(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        maestria = Maestria.objects.get(pk=id)
        maestria.delete()
        return DeleteMaestria(ok=True)

class Query(graphene.ObjectType):
    all_maestrias = graphene.List(MaestriaType)
    maestria = graphene.Field(MaestriaType, id=graphene.ID(required=True))

    def resolve_all_maestrias(root, info):
        return Maestria.objects.all()

    def resolve_maestria(root, info, id):
        return Maestria.objects.get(pk=id)

class Mutation(graphene.ObjectType):
    create_maestria = CreateMaestria.Field()
    update_maestria = UpdateMaestria.Field()
    delete_maestria = DeleteMaestria.Field()
