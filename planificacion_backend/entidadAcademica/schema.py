import graphene
from graphene_django.types import DjangoObjectType
from .models import EntidadAcademica

class EntidadAcademicaType(DjangoObjectType):
    class Meta:
        model = EntidadAcademica

class Query(graphene.ObjectType):
    all_entidades = graphene.List(EntidadAcademicaType)

    def resolve_all_entidades(root, info):
        return EntidadAcademica.objects.all()

class CreateEntidad(graphene.Mutation):
    class Arguments:
        id_dependiente = graphene.Int()
        id_alt = graphene.Int()
        tipo = graphene.Int(required=True)
        lugar = graphene.Int(required=True)
        nombre = graphene.String(required=True)
        sigla = graphene.String(required=True)
        sem_creacion = graphene.String(required=True)
        ano_creacion = graphene.Int(required=True)
        fecha_creacion = graphene.types.datetime.Date(required=True)
        n_resol_creacion = graphene.String(required=True)
        id_contable = graphene.Int(required=True)
        sem_fin = graphene.Int()
        ano_fin = graphene.Int()
        fecha_baja = graphene.types.datetime.Date()
        n_resol_baja = graphene.String()
        estado = graphene.Int(required=True)

    entidad = graphene.Field(EntidadAcademicaType)

    def mutate(self, info, **kwargs):
        entidad = EntidadAcademica.objects.create(**kwargs)
        return CreateEntidad(entidad=entidad)

class UpdateEntidad(graphene.Mutation):
    class Arguments:
        id_ea = graphene.ID(required=True)
        id_dependiente = graphene.Int()
        id_alt = graphene.Int()
        tipo = graphene.Int()
        lugar = graphene.Int()
        nombre = graphene.String()
        sigla = graphene.String()
        sem_creacion = graphene.String()
        ano_creacion = graphene.Int()
        fecha_creacion = graphene.types.datetime.Date()
        n_resol_creacion = graphene.String()
        id_contable = graphene.Int()
        sem_fin = graphene.Int()
        ano_fin = graphene.Int()
        fecha_baja = graphene.types.datetime.Date()
        n_resol_baja = graphene.String()
        estado = graphene.Int()

    entidad = graphene.Field(EntidadAcademicaType)

    def mutate(self, info, id_ea, **kwargs):
        entidad = EntidadAcademica.objects.get(pk=id_ea)
        for key, value in kwargs.items():
            setattr(entidad, key, value)
        entidad.save()
        return UpdateEntidad(entidad=entidad)

class DeleteEntidad(graphene.Mutation):
    class Arguments:
        id_ea = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id_ea):
        try:
            EntidadAcademica.objects.get(pk=id_ea).delete()
            return DeleteEntidad(success=True)
        except EntidadAcademica.DoesNotExist:
            return DeleteEntidad(success=False)

class Mutation(graphene.ObjectType):
    create_entidad = CreateEntidad.Field()
    update_entidad = UpdateEntidad.Field()
    delete_entidad = DeleteEntidad.Field()
