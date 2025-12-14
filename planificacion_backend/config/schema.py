import graphene
import graphql_jwt

from historico.schema import Query as HistoricoQuery, Mutation as HistoricoMutation
from entidadAcademica.schema import Query as EntidadQuery, Mutation as EntidadMutation
from cargo.schema import Query as CargoQuery, Mutation as CargoMutation
from programa.schema import Query as ProgramaQuery, Mutation as ProgramaMutation
from accionCortoPlazo.schema import Query as AccionQuery, Mutation as AccionMutation
from reglasTitulacion.schema import Query as ReglasQuery, Mutation as ReglasMutation
from docente.schema import Query as DocenteQuery, Mutation as DocenteMutation
from estudiante.schema import Query as EstudianteQuery, Mutation as EstudianteMutation
from horario.schema import Query as HorarioQuery, Mutation as HorarioMutation
from maestria.schema import Query as MaestriaQuery, Mutation as MaestriaMutation
from modulosInscritos.schema import Query as ModuloInscritoQuery, Mutation as ModuloInscritoMutation
from notas.schema import Query as NotaQuery, Mutation as NotaMutation
from readmision.schema import Query as ReadmisionQuery, Mutation as ReadmisionMutation

class Query(
	HistoricoQuery, 
	EntidadQuery, 
	CargoQuery, 
	ProgramaQuery, 
	AccionQuery, 
	ReglasQuery, 
	DocenteQuery,
    	EstudianteQuery,
    	HorarioQuery,
    	MaestriaQuery,
    	ModuloInscritoQuery,
    	NotaQuery,
    	ReadmisionQuery,
	graphene.ObjectType):
    pass

class Mutation(
	HistoricoMutation, 
	EntidadMutation, 
	CargoMutation, 
	ProgramaMutation, 
	AccionMutation, 
	ReglasMutation, 
	DocenteMutation,
    	EstudianteMutation,
    	HorarioMutation,
    	MaestriaMutation,
    	ModuloInscritoMutation,
    	NotaMutation,
    	ReadmisionMutation,
	graphene.ObjectType):
    

# ✅ Mutaciones de autenticación con JWT
    token_auth = graphql_jwt.ObtainJSONWebToken.Field()
    verify_token = graphql_jwt.Verify.Field()
    refresh_token = graphql_jwt.Refresh.Field()

# Definir el esquema global
schema = graphene.Schema(query=Query, mutation=Mutation)
