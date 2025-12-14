import graphene
from graphene_django.types import DjangoObjectType
from .models import Horario
import datetime

class HorarioType(DjangoObjectType):
    class Meta:
        model = Horario
        fields = ("id", "docente", "dia", "hora_inicio", "hora_fin", "aula", "estado")

class CreateHorario(graphene.Mutation):
    class Arguments:
        docente_id = graphene.Int(required=False)
        dia = graphene.String(required=True)
        hora_inicio = graphene.String(required=False)
        hora_fin = graphene.String(required=False)
        aula = graphene.String(required=False)
        estado = graphene.String()

    horario = graphene.Field(HorarioType)

    def mutate(self, info, dia, docente_id=None, hora_inicio=None, hora_fin=None, aula=None, estado="Activo"):
        # Parsear las horas si vienen en formato HH:mm
        hora_inicio_obj = None
        hora_fin_obj = None
        if hora_inicio:
            hora_inicio_obj = datetime.datetime.strptime(hora_inicio, "%H:%M").time()
        if hora_fin:
            hora_fin_obj = datetime.datetime.strptime(hora_fin, "%H:%M").time()

        horario = Horario.objects.create(
            docente_id=docente_id,
            dia=dia,
            hora_inicio=hora_inicio_obj,
            hora_fin=hora_fin_obj,
            aula=aula,
            estado=estado
        )
        return CreateHorario(horario=horario)

class UpdateHorario(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        docente_id = graphene.Int()
        dia = graphene.String()
        hora_inicio = graphene.String()
        hora_fin = graphene.String()
        aula = graphene.String()
        estado = graphene.String()

    horario = graphene.Field(HorarioType)

    def mutate(self, info, id, docente_id=None, dia=None, hora_inicio=None, hora_fin=None, aula=None, estado=None):
        horario = Horario.objects.get(pk=id)
        if docente_id is not None:
            horario.docente_id = docente_id
        if dia is not None:
            horario.dia = dia
        if hora_inicio is not None:
            horario.hora_inicio = datetime.datetime.strptime(hora_inicio, "%H:%M").time()
        if hora_fin is not None:
            horario.hora_fin = datetime.datetime.strptime(hora_fin, "%H:%M").time()
        if aula is not None:
            horario.aula = aula
        if estado is not None:
            horario.estado = estado
        horario.save()
        return UpdateHorario(horario=horario)

class DeleteHorario(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        horario = Horario.objects.get(pk=id)
        horario.delete()
        return DeleteHorario(ok=True)

class Query(graphene.ObjectType):
    all_horarios = graphene.List(HorarioType)
    horario = graphene.Field(HorarioType, id=graphene.ID(required=True))

    def resolve_all_horarios(root, info):
        return Horario.objects.all()

    def resolve_horario(root, info, id):
        return Horario.objects.get(pk=id)

class Mutation(graphene.ObjectType):
    create_horario = CreateHorario.Field()
    update_horario = UpdateHorario.Field()
    delete_horario = DeleteHorario.Field()
