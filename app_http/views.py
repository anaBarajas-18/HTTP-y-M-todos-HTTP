import json
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt

# BD
tareas = {}
contador_id = 1

@csrf_exempt
def manejar_tareas(request):
   
    global contador_id
    
    if request.method == 'GET':
        # Lista todas las tareas
        return JsonResponse(list(tareas.values()), safe=False, status=200)
    
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            nueva_tarea = {
                'id': contador_id,
                'titulo': data.get('titulo', 'Sin título'),
                'descripcion': data.get('descripcion', ''),
                'completada': data.get('completada', False)
            }
            tareas[contador_id] = nueva_tarea
            contador_id += 1
            return JsonResponse(nueva_tarea, status=201)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'JSON inválido'}, status=400)
    
    return HttpResponse(status=405)

@csrf_exempt
def manejar_tarea_detalle(request, tarea_id):
 
    
    tarea = tareas.get(tarea_id)
    if not tarea:
        return JsonResponse({'error': 'Tarea no encontrada'}, status=404)
    
    if request.method == 'GET':
        return JsonResponse(tarea, status=200)
    
    elif request.method == 'PUT':
        try:
            data = json.loads(request.body)
            tarea['titulo'] = data.get('titulo', tarea['titulo'])
            tarea['descripcion'] = data.get('descripcion', tarea['descripcion'])
            tarea['completada'] = data.get('completada', tarea['completada'])
            tareas[tarea_id] = tarea
            return JsonResponse(tarea, status=200)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'JSON inválido'}, status=400)
    
    elif request.method == 'DELETE':
        del tareas[tarea_id]
        return HttpResponse(status=204)
    
    return HttpResponse(status=405)