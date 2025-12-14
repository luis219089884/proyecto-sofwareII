import graphene
from graphene_django.types import DjangoObjectType
from .models import AccionCortoPlazo
from programa.models import Programa

class AccionCortoPlazoType(DjangoObjectType):
    class Meta:
        model = AccionCortoPlazo
        fields = ("id", "descripcion", "estado", "programa")

class Query(graphene.ObjectType):
    all_acciones = graphene.List(AccionCortoPlazoType)
    accion_by_id = graphene.Field(AccionCortoPlazoType, id=graphene.ID(required=True))

    def resolve_all_acciones(root, info):
        return AccionCortoPlazo.objects.select_related("programa").all()

    def resolve_accion_by_id(root, info, id):
        return AccionCortoPlazo.objects.get(pk=id)

class CreateAccion(graphene.Mutation):
    class Arguments:
        descripcion = graphene.String(required=True)
        estado = graphene.Int()
        programa_id = graphene.ID(required=True)

    accion = graphene.Field(AccionCortoPlazoType)

    def mutate(self, info, descripcion, estado=1, programa_id=None):
        programa = Programa.objects.get(pk=programa_id)
        a = AccionCortoPlazo(descripcion=descripcion, estado=estado, programa=programa)
        a.save()
        return CreateAccion(accion=a)

class UpdateAccion(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        descripcion = graphene.String()
        estado = graphene.Int()
        programa_id = graphene.ID()

    accion = graphene.Field(AccionCortoPlazoType)

    def mutate(self, info, id, descripcion=None, estado=None, programa_id=None):
        a = AccionCortoPlazo.objects.get(pk=id)
        if descripcion is not None:
            a.descripcion = descripcion
        if estado is not None:
            a.estado = estado
        if programa_id is not None:
            a.programa = Programa.objects.get(pk=programa_id)
        a.save()
        return UpdateAccion(accion=a)

class DeleteAccion(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        AccionCortoPlazo.objects.get(pk=id).delete()
        return DeleteAccion(ok=True)

class Mutation(graphene.ObjectType):
    create_accion = CreateAccion.Field()
    update_accion = UpdateAccion.Field()
    delete_accion = DeleteAccion.Field()
