import graphene
from graphene_django.types import DjangoObjectType
from .models import Cargo

class CargoType(DjangoObjectType):
    class Meta:
        model = Cargo
        fields = ("id", "cargo", "especificarCargo")

class Query(graphene.ObjectType):
    all_cargos = graphene.List(CargoType)

    def resolve_all_cargos(root, info):
        return Cargo.objects.all()

class CreateCargo(graphene.Mutation):
    class Arguments:
        cargo = graphene.String(required=True)
        especificarCargo = graphene.String()

    cargo_obj = graphene.Field(CargoType)

    def mutate(self, info, cargo, especificarCargo=None):
        new_cargo = Cargo(cargo=cargo, especificarCargo=especificarCargo)
        new_cargo.save()
        return CreateCargo(cargo_obj=new_cargo)

class UpdateCargo(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        cargo = graphene.String()
        especificarCargo = graphene.String()

    cargo_obj = graphene.Field(CargoType)

    def mutate(self, info, id, cargo=None, especificarCargo=None):
        cargo_obj = Cargo.objects.get(pk=id)
        if cargo is not None:
            cargo_obj.cargo = cargo
        if especificarCargo is not None:
            cargo_obj.especificarCargo = especificarCargo
        cargo_obj.save()
        return UpdateCargo(cargo_obj=cargo_obj)

class DeleteCargo(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        Cargo.objects.get(pk=id).delete()
        return DeleteCargo(ok=True)

class Mutation(graphene.ObjectType):
    create_cargo = CreateCargo.Field()
    update_cargo = UpdateCargo.Field()
    delete_cargo = DeleteCargo.Field()
