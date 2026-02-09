from django.shortcuts import render, redirect, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Ticket, Comentario, Equipo

@login_required
def lista_tickets(request):
    if request.user.is_staff:
        base_tickets = Ticket.objects.all()
    else:
        base_tickets = Ticket.objects.filter(creado_por=request.user)
    
    tickets = base_tickets.order_by('-fecha_creacion')
    
    stats = {
        'abiertos': base_tickets.filter(estado='abierto').count(),
        'proceso': base_tickets.filter(estado='proceso').count(),
        'cerrados': base_tickets.filter(estado='cerrado').count(),
    }
    
    # Obtenemos los equipos asignados al usuario actual
    mis_equipos = Equipo.objects.filter(asignado_a=request.user)
    
    return render(request, 'tickets/lista.html', {
        'tickets': tickets, 
        'stats': stats,
        'mis_equipos': mis_equipos
    })

@login_required
def crear_ticket(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        Ticket.objects.create(
            titulo=titulo, 
            descripcion=descripcion, 
            creado_por=request.user
        )
        return redirect('lista_tickets')
    return render(request, 'tickets/crear.html')

@login_required
def detalle_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    if not request.user.is_staff and ticket.creado_por != request.user:
        return redirect('lista_tickets')

    if request.method == 'POST':
        texto = request.POST.get('comentario')
        if texto:
            Comentario.objects.create(ticket=ticket, autor=request.user, texto=texto)
            if request.user.is_staff and ticket.estado == 'abierto':
                ticket.estado = 'proceso'
                ticket.save()
        return redirect('detalle_ticket', ticket_id=ticket.id)

    return render(request, 'tickets/detalle.html', {'ticket': ticket})

@login_required
def cerrar_ticket(request, ticket_id):
    if request.user.is_staff:
        ticket = get_object_or_404(Ticket, id=ticket_id)
        ticket.estado = 'cerrado'
        ticket.save()
    return redirect('detalle_ticket', ticket_id=ticket_id)


def finalizar_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    if request.method == 'POST':
        ticket.tecnico = request.user  # Asignamos al usuario que está logueado
        ticket.estado = 'Finalizado'
        ticket.fecha_finalizacion = timezone.now()
        ticket.save()
        
    return redirect('lista_tickets') # O el nombre de tu vista principal
