import graphene
from graphene_django.types import DjangoObjectType
from .models import ModuloInscrito

class ModuloInscritoType(DjangoObjectType):
    class Meta:
        model = ModuloInscrito
        fields = ("id", "estudiante", "maestria", "docente", "horario", "aula", "fecha_inscripcion", "progreso", "estado")

class CreateModuloInscrito(graphene.Mutation):
    class Arguments:
        estudiante_id = graphene.Int()
        maestria_id = graphene.Int()
        docente_id = graphene.Int()
        horario_id = graphene.Int()
        aula = graphene.String()
        fecha_inscripcion = graphene.String()
        progreso = graphene.Float()   # ✅ ahora Float
        estado = graphene.String()

    modulo_inscrito = graphene.Field(ModuloInscritoType)

    def mutate(self, info, estudiante_id=None, maestria_id=None, docente_id=None, horario_id=None, aula=None, fecha_inscripcion=None, progreso=0.0, estado="Activo"):
        # Validación: progreso entre 0 y 100
        if progreso < 0 or progreso > 100:
            raise Exception("El progreso debe estar entre 0 y 100")

        # Validación: evitar inscripción duplicada
        if estudiante_id and maestria_id:
            if ModuloInscrito.objects.filter(estudiante_id=estudiante_id, maestria_id=maestria_id).exists():
                raise Exception("El estudiante ya está inscrito en esta maestría")

        modulo_inscrito = ModuloInscrito.objects.create(
            estudiante_id=estudiante_id,
            maestria_id=maestria_id,
            docente_id=docente_id,
            horario_id=horario_id,
            aula=aula,
            fecha_inscripcion=fecha_inscripcion,
            progreso=progreso,
            estado=estado
        )
        return CreateModuloInscrito(modulo_inscrito=modulo_inscrito)

class UpdateModuloInscrito(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        estudiante_id = graphene.Int()
        maestria_id = graphene.Int()
        docente_id = graphene.Int()
        horario_id = graphene.Int()
        aula = graphene.String()
        fecha_inscripcion = graphene.String()
        progreso = graphene.Float()
        estado = graphene.String()

    modulo_inscrito = graphene.Field(ModuloInscritoType)

    def mutate(self, info, id, estudiante_id=None, maestria_id=None, docente_id=None, horario_id=None, aula=None, fecha_inscripcion=None, progreso=None, estado=None):
        modulo_inscrito = ModuloInscrito.objects.get(pk=id)
        if estudiante_id is not None:
            modulo_inscrito.estudiante_id = estudiante_id
        if maestria_id is not None:
            modulo_inscrito.maestria_id = maestria_id
        if docente_id is not None:
            modulo_inscrito.docente_id = docente_id
        if horario_id is not None:
            modulo_inscrito.horario_id = horario_id
        if aula is not None:
            modulo_inscrito.aula = aula
        if fecha_inscripcion is not None:
            modulo_inscrito.fecha_inscripcion = fecha_inscripcion
        if progreso is not None:
            if progreso < 0 or progreso > 100:
                raise Exception("El progreso debe estar entre 0 y 100")
            modulo_inscrito.progreso = progreso
        if estado is not None:
            modulo_inscrito.estado = estado
        modulo_inscrito.save()
        return UpdateModuloInscrito(modulo_inscrito=modulo_inscrito)

class DeleteModuloInscrito(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        modulo_inscrito = ModuloInscrito.objects.get(pk=id)
        modulo_inscrito.delete()
        return DeleteModuloInscrito(ok=True)

class Query(graphene.ObjectType):
    all_modulos_inscritos = graphene.List(ModuloInscritoType)
    modulo_inscrito = graphene.Field(ModuloInscritoType, id=graphene.ID(required=True))

    def resolve_all_modulos_inscritos(root, info):
        return ModuloInscrito.objects.all()

    def resolve_modulo_inscrito(root, info, id):
        return ModuloInscrito.objects.get(pk=id)

class Mutation(graphene.ObjectType):
    create_modulo_inscrito = CreateModuloInscrito.Field()
    update_modulo_inscrito = UpdateModuloInscrito.Field()
    delete_modulo_inscrito = DeleteModuloInscrito.Field()
