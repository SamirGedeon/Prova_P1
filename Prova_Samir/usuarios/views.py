from django.http import JsonResponse
from .models import Usuario

def listar_usuarios(request):
    usuarios = Usuario.objects.all()
    data = []
    for u in usuarios:
        data.append({
            "id": u.id,
            "nome": u.nome,
            "email": u.email,
            "ativo": u.ativo,
            "data_criacao": u.data_criacao.strftime("%d/%m/%Y %H:%M")
        })
    return JsonResponse({"status": "success", "data": data})

def buscar_usuario_por_id(request, id):
    try:
        u = Usuario.objects.get(id=id)
        return JsonResponse({
            "status": "success",
            "data": {
                "id": u.id,
                "nome": u.nome,
                "email": u.email,
                "ativo": u.ativo,
                "data_criacao": u.data_criacao.strftime("%d/%m/%Y %H:%M")
            }
        })
    except Usuario.DoesNotExist:
        return JsonResponse({
            "status": "error",
            "message": "Usuário não encontrado"
        }, status=404)
