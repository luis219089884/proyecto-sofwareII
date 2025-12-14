import graphene
from graphene_django.types import DjangoObjectType
from .models import Historico

# ✅ Tipo GraphQL basado en el modelo Django
class HistoricoType(DjangoObjectType):
    class Meta:
        model = Historico

# ✅ Mutación para crear un registro
class CreateHistorico(graphene.Mutation):
    class Arguments:
        idOm = graphene.Int()
        idConvalidacion = graphene.Int()
        idPersona = graphene.Int()
        idOe = graphene.Int()
        idMateria = graphene.Int()
        idOrigen = graphene.Int()
        idGrupo = graphene.Int()
        estadoNota = graphene.String()
        nota = graphene.Float()

    historico = graphene.Field(HistoricoType)

    def mutate(self, info, **kwargs):
        historico = Historico.objects.create(
            id_om=kwargs.get("idOm"),
            id_convalidacion=kwargs.get("idConvalidacion"),
            id_persona=kwargs.get("idPersona"),
            id_oe=kwargs.get("idOe"),
            id_materia=kwargs.get("idMateria"),
            id_origen=kwargs.get("idOrigen"),
            id_grupo=kwargs.get("idGrupo"),
            estado_nota=kwargs.get("estadoNota"),
            nota=kwargs.get("nota"),
        )
        return CreateHistorico(historico=historico)

# ✅ Mutación para actualizar un registro
class UpdateHistorico(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        idOm = graphene.Int()
        idConvalidacion = graphene.Int()
        idPersona = graphene.Int()
        idOe = graphene.Int()
        idMateria = graphene.Int()
        idOrigen = graphene.Int()
        idGrupo = graphene.Int()
        estadoNota = graphene.String()
        nota = graphene.Float()

    historico = graphene.Field(HistoricoType)

    def mutate(self, info, id, **kwargs):
        historico = Historico.objects.get(pk=id)
        if "idOm" in kwargs: historico.id_om = kwargs["idOm"]
        if "idConvalidacion" in kwargs: historico.id_convalidacion = kwargs["idConvalidacion"]
        if "idPersona" in kwargs: historico.id_persona = kwargs["idPersona"]
        if "idOe" in kwargs: historico.id_oe = kwargs["idOe"]
        if "idMateria" in kwargs: historico.id_materia = kwargs["idMateria"]
        if "idOrigen" in kwargs: historico.id_origen = kwargs["idOrigen"]
        if "idGrupo" in kwargs: historico.id_grupo = kwargs["idGrupo"]
        if "estadoNota" in kwargs: historico.estado_nota = kwargs["estadoNota"]
        if "nota" in kwargs: historico.nota = kwargs["nota"]
        historico.save()
        return UpdateHistorico(historico=historico)

# ✅ Mutación para eliminar un registro
class DeleteHistorico(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        Historico.objects.filter(pk=id).delete()
        return DeleteHistorico(success=True)

# ✅ Consulta para obtener todos los registros
class Query(graphene.ObjectType):
    allHistoricos = graphene.List(HistoricoType)

    def resolve_allHistoricos(root, info):
        return Historico.objects.all()

# ✅ Mutaciones disponibles
class Mutation(graphene.ObjectType):
    createHistorico = CreateHistorico.Field()
    updateHistorico = UpdateHistorico.Field()
    deleteHistorico = DeleteHistorico.Field()

# ✅ Esquema final
schema = graphene.Schema(query=Query, mutation=Mutation)
