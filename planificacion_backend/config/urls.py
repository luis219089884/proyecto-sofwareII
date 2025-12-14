
from django.contrib import admin
from django.urls import path, include
from django.views.decorators.csrf import csrf_exempt
from graphene_django.views import GraphQLView
from config.schema import schema  # ✅ importa el esquema combinado

#urlpatterns = [
#    path("graphql/", csrf_exempt(GraphQLView.as_view(graphiql=True))),
#]

urlpatterns = [
    path('admin/', admin.site.urls),  # ✅ habilita /admin
    path('graphql/', csrf_exempt(GraphQLView.as_view(graphiql=True, schema=schema))),
]
