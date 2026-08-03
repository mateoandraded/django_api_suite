from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import uuid

data_list = [
    {'id': str(uuid.uuid4()), 'name': 'User01', 'email': 'user01@example.com', 'is_active': True},
    {'id': str(uuid.uuid4()), 'name': 'User02', 'email': 'user02@example.com', 'is_active': True},
    {'id': str(uuid.uuid4()), 'name': 'User03', 'email': 'user03@example.com', 'is_active': False},
]


class DemoRestApi(APIView):
    def get(self, request):
        active_items = [item for item in data_list if item.get('is_active', False)]
        return Response(active_items, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data
        if 'name' not in data or 'email' not in data:
            return Response({'error': 'Faltan campos requeridos.'}, status=status.HTTP_400_BAD_REQUEST)
        data['id'] = str(uuid.uuid4())
        data['is_active'] = True
        data_list.append(data)
        return Response({'message': 'Dato guardado exitosamente.', 'data': data}, status=status.HTTP_201_CREATED)


class DemoRestApiItem(APIView):
    def get(self, request, id):
        for item in data_list:
            if item['id'] == id:
                return Response(item, status=status.HTTP_200_OK)
        return Response({'error': 'Dato no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, id):
        for item in data_list:
            if item['id'] == id:
                data = request.data
                if 'name' not in data or 'email' not in data:
                    return Response({'error': 'Faltan campos requeridos.'}, status=status.HTTP_400_BAD_REQUEST)
                item['name'] = data['name']
                item['email'] = data['email']
                item['is_active'] = data.get('is_active', item['is_active'])
                return Response({'message': 'Dato actualizado exitosamente.', 'data': item}, status=status.HTTP_200_OK)
        return Response({'error': 'Dato no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, id):
        for item in data_list:
            if item['id'] == id:
                data = request.data
                for key in ('name', 'email', 'is_active'):
                    if key in data:
                        item[key] = data[key]
                return Response({'message': 'Dato modificado exitosamente.', 'data': item}, status=status.HTTP_200_OK)
        return Response({'error': 'Dato no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, id):
        for item in data_list:
            if item['id'] == id:
                item['is_active'] = False
                return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({'error': 'Dato no encontrado.'}, status=status.HTTP_404_NOT_FOUND)
