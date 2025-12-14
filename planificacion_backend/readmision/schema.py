import graphene
from graphene_django.types import DjangoObjectType
from .models import Readmision

class ReadmisionType(DjangoObjectType):
    class Meta:
        model = Readmision
        fields = ("id", "estudiante", "maestria", "motivo_abandono", "requisitos", "estado", "fecha_solicitud")

class CreateReadmision(graphene.Mutation):
    class Arguments:
        estudiante_id = graphene.Int()
        maestria_id = graphene.Int()
        motivo_abandono = graphene.String()
        requisitos = graphene.String()
        estado = graphene.String()

    readmision = graphene.Field(ReadmisionType)

    def mutate(self, info, estudiante_id=None, maestria_id=None, motivo_abandono=None, requisitos=None, estado="solicitud"):
        estados_validos = ["solicitud", "revision", "aceptado", "rechazado"]
        if estado not in estados_validos:
            raise Exception(f"Estado inválido. Debe ser uno de: {', '.join(estados_validos)}")

        readmision = Readmision.objects.create(
            estudiante_id=estudiante_id,
            maestria_id=maestria_id,
            motivo_abandono=motivo_abandono,
            requisitos=requisitos,
            estado=estado
        )
        return CreateReadmision(readmision=readmision)

class UpdateReadmision(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        estudiante_id = graphene.Int()
        maestria_id = graphene.Int()
        motivo_abandono = graphene.String()
        requisitos = graphene.String()
        estado = graphene.String()

    readmision = graphene.Field(ReadmisionType)

    def mutate(self, info, id, estudiante_id=None, maestria_id=None, motivo_abandono=None, requisitos=None, estado=None):
        obj = Readmision.objects.get(pk=id)
        if estudiante_id is not None:
            obj.estudiante_id = estudiante_id
        if maestria_id is not None:
            obj.maestria_id = maestria_id
        if motivo_abandono is not None:
            obj.motivo_abandono = motivo_abandono
        if requisitos is not None:
            obj.requisitos = requisitos
        if estado is not None:
            estados_validos = ["solicitud", "revision", "aceptado", "rechazado"]
            if estado not in estados_validos:
                raise Exception(f"Estado inválido. Debe ser uno de: {', '.join(estados_validos)}")
            obj.estado = estado
        obj.save()
        return UpdateReadmision(readmision=obj)

class DeleteReadmision(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        Readmision.objects.filter(pk=id).delete()
        return DeleteReadmision(ok=True)

class Query(graphene.ObjectType):
    all_readmisiones = graphene.List(ReadmisionType)
    readmision = graphene.Field(ReadmisionType, id=graphene.ID(required=True))

    def resolve_all_readmisiones(root, info):
        return Readmision.objects.all()

    def resolve_readmision(root, info, id):
        return Readmision.objects.get(pk=id)

class Mutation(graphene.ObjectType):
    create_readmision = CreateReadmision.Field()
    update_readmision = UpdateReadmision.Field()
    delete_readmision = DeleteReadmision.Field()
