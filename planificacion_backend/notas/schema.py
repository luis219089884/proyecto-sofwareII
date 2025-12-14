import graphene
from graphene_django.types import DjangoObjectType
from django.db.models import Avg
from .models import Nota

class NotaType(DjangoObjectType):
    class Meta:
        model = Nota
        fields = ("id", "estudiante", "modulo_inscrito", "calificacion", "estado")

class CreateNota(graphene.Mutation):
    class Arguments:
        estudiante_id = graphene.Int()
        modulo_inscrito_id = graphene.Int()
        calificacion = graphene.Float()   # ✅ ahora Float
        estado = graphene.String()

    nota = graphene.Field(NotaType)

    def mutate(self, info, estudiante_id=None, modulo_inscrito_id=None, calificacion=None, estado="Cursando"):
        # Validación: nota entre 0 y 100
        if calificacion is not None and (calificacion < 0 or calificacion > 100):
            raise Exception("La calificación debe estar entre 0 y 100")

        nota = Nota.objects.create(
            estudiante_id=estudiante_id,
            modulo_inscrito_id=modulo_inscrito_id,
            calificacion=calificacion,
            estado=estado
        )
        return CreateNota(nota=nota)

class UpdateNota(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        estudiante_id = graphene.Int()
        modulo_inscrito_id = graphene.Int()
        calificacion = graphene.Float()
        estado = graphene.String()

    nota = graphene.Field(NotaType)

    def mutate(self, info, id, estudiante_id=None, modulo_inscrito_id=None, calificacion=None, estado=None):
        nota = Nota.objects.get(pk=id)
        if estudiante_id is not None:
            nota.estudiante_id = estudiante_id
        if modulo_inscrito_id is not None:
            nota.modulo_inscrito_id = modulo_inscrito_id
        if calificacion is not None:
            if calificacion < 0 or calificacion > 100:
                raise Exception("La calificación debe estar entre 0 y 100")
            nota.calificacion = calificacion
        if estado is not None:
            nota.estado = estado
        nota.save()
        return UpdateNota(nota=nota)

class DeleteNota(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        nota = Nota.objects.get(pk=id)
        nota.delete()
        return DeleteNota(ok=True)

class Query(graphene.ObjectType):
    all_notas = graphene.List(NotaType)
    nota = graphene.Field(NotaType, id=graphene.ID(required=True))
    promedio_por_estudiante = graphene.Float(estudiante_id=graphene.Int(required=True))

    def resolve_all_notas(root, info):
        return Nota.objects.all()

    def resolve_nota(root, info, id):
        return Nota.objects.get(pk=id)

    def resolve_promedio_por_estudiante(root, info, estudiante_id):
        agg = Nota.objects.filter(estudiante_id=estudiante_id, calificacion__isnull=False).aggregate(avg=Avg("calificacion"))
        return float(agg["avg"]) if agg["avg"] is not None else 0.0

class Mutation(graphene.ObjectType):
    create_nota = CreateNota.Field()
    update_nota = UpdateNota.Field()
    delete_nota = DeleteNota.Field()
