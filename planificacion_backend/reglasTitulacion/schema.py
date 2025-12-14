import graphene
from graphene_django.types import DjangoObjectType
from .models import ReglaTitulacion

class ReglaTitulacionType(DjangoObjectType):
    class Meta:
        model = ReglaTitulacion

class Query(graphene.ObjectType):
    all_reglas_titulacion = graphene.List(ReglaTitulacionType)

    def resolve_all_reglas_titulacion(root, info):
        return ReglaTitulacion.objects.all()

class CreateReglaTitulacion(graphene.Mutation):
    class Arguments:
        fecha_ini = graphene.Date()
        fecha_fin = graphene.Date()
        denominacion_titulo_academico = graphene.String()
        denominacion_provision_nacional = graphene.String()
        cred_o = graphene.Int()
        ht_o = graphene.Int()
        hp_o = graphene.Int()
        estado = graphene.Int()
        tiene_acta = graphene.Boolean()
        tiene_readmision = graphene.Boolean()
        cred_normales = graphene.Int()
        cred_actualizacion = graphene.Int()
        tiempo_defensa = graphene.Time()

    regla = graphene.Field(ReglaTitulacionType)

    def mutate(self, info, **kwargs):
        regla = ReglaTitulacion.objects.create(**kwargs)
        return CreateReglaTitulacion(regla=regla)

class UpdateReglaTitulacion(graphene.Mutation):
    class Arguments:
        id_rt = graphene.ID(required=True)
        fecha_ini = graphene.Date()
        fecha_fin = graphene.Date()
        denominacion_titulo_academico = graphene.String()
        denominacion_provision_nacional = graphene.String()
        cred_o = graphene.Int()
        ht_o = graphene.Int()
        hp_o = graphene.Int()
        estado = graphene.Int()
        tiene_acta = graphene.Boolean()
        tiene_readmision = graphene.Boolean()
        cred_normales = graphene.Int()
        cred_actualizacion = graphene.Int()
        tiempo_defensa = graphene.Time()

    regla = graphene.Field(ReglaTitulacionType)

    def mutate(self, info, id_rt, **kwargs):
        regla = ReglaTitulacion.objects.get(pk=id_rt)
        for key, value in kwargs.items():
            setattr(regla, key, value)
        regla.save()
        return UpdateReglaTitulacion(regla=regla)

class DeleteReglaTitulacion(graphene.Mutation):
    class Arguments:
        id_rt = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id_rt):
        ReglaTitulacion.objects.get(pk=id_rt).delete()
        return DeleteReglaTitulacion(ok=True)

class Mutation(graphene.ObjectType):
    create_regla_titulacion = CreateReglaTitulacion.Field()
    update_regla_titulacion = UpdateReglaTitulacion.Field()
    delete_regla_titulacion = DeleteReglaTitulacion.Field()
