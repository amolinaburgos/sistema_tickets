from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_tickets, name='lista_tickets'),
    path('nuevo/', views.crear_ticket, name='crear_ticket'),
    path('ticket/<int:ticket_id>/', views.detalle_ticket, name='detalle_ticket'),
    path('ticket/<int:ticket_id>/cerrar/', views.cerrar_ticket, name='cerrar_ticket'),
]
