from django.urls import path
from . import views


urlpatterns = [
   path('', views.index, name='index'),
   path('empresas/', views.lista_empresas, name='lista_empresas'),
   path('empresas/nueva/', views.crear_empresa, name='crear_empresa'),
   path('empresas/editar/<int:empresa_id>/', views.editar_empresa, name='editar_empresa'),
   path('empresas/eliminar/', views.eliminar_empresa, name='eliminar_empresas'),
   path('empresas/eliminar/<int:empresa_id>/', views.eliminar_empresa, name='eliminar_empresa'),
   path('beacons/', views.lista_beacons, name='lista_beacons'),
   path('beacons/nuevo/', views.crear_beacon, name='crear_beacon'),
   path('beacons/editar/<int:beacon_id>/', views.editar_beacon, name='editar_beacon'),
   path('beacons/eliminar/', views.eliminar_beacon, name='eliminar_beacons'),
   path('beacons/eliminar/<int:beacon_id>/', views.eliminar_beacon, name='eliminar_beacon'),
]