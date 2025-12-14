import graphene
from graphene_django.types import DjangoObjectType
from .models import Programa

class ProgramaType(DjangoObjectType):
    class Meta:
        model = Programa
        fields = ("id", "descripcion", "cod_prog", "estado")

class Query(graphene.ObjectType):
    all_programas = graphene.List(ProgramaType)
    programa_by_id = graphene.Field(ProgramaType, id=graphene.ID(required=True))

    def resolve_all_programas(root, info):
        return Programa.objects.all()

    def resolve_programa_by_id(root, info, id):
        return Programa.objects.get(pk=id)

class CreatePrograma(graphene.Mutation):
    class Arguments:
        descripcion = graphene.String(required=True)
        cod_prog = graphene.String(required=True)
        estado = graphene.Int()

    programa = graphene.Field(ProgramaType)

    def mutate(self, info, descripcion, cod_prog, estado=1):
        p = Programa(descripcion=descripcion, cod_prog=cod_prog, estado=estado)
        p.save()
        return CreatePrograma(programa=p)

class UpdatePrograma(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        descripcion = graphene.String()
        cod_prog = graphene.String()
        estado = graphene.Int()

    programa = graphene.Field(ProgramaType)

    def mutate(self, info, id, descripcion=None, cod_prog=None, estado=None):
        p = Programa.objects.get(pk=id)
        if descripcion is not None:
            p.descripcion = descripcion
        if cod_prog is not None:
            p.cod_prog = cod_prog
        if estado is not None:
            p.estado = estado
        p.save()
        return UpdatePrograma(programa=p)

class DeletePrograma(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        Programa.objects.get(pk=id).delete()
        return DeletePrograma(ok=True)

class Mutation(graphene.ObjectType):
    create_programa = CreatePrograma.Field()
    update_programa = UpdatePrograma.Field()
    delete_programa = DeletePrograma.Field()
