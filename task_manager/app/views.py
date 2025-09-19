from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import TaskModel
from .serializers import *
import sys

# GET Endpoint to list all tasks for the current user
class TaskListView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    """
    TaskListView GET Endpoint to list all tasks for the current user
    """

    def get(self, request):
        try:
            tasks = TaskModel.objects.filter(user=request.user)
            serializer = TaskSerializer(tasks, many=True)
            return Response({"data": serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            print(f"Error in TaskListView at line {exc_tb.tb_lineno}, Error: {e}")
            return Response({'status': 'error', 'message': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# GET Endpoint to retrieve single task for the current user
class TaskDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    """
    TaskDetailView GET Endpoint to retrieve single task for the current user
    """
    def get(self, request, id):
        try:
            task = TaskModel.objects.get(pk=id, user=request.user)
            serializer = TaskSerializer(task)
            return Response({"data": serializer.data}, status=status.HTTP_200_OK)
        except TaskModel.DoesNotExist:
            return Response({'status': 'error', 'message': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            print(f"Error in TaskDetailView at line {exc_tb.tb_lineno}, Error: {e}")
            return Response({'status': 'error', 'message': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

#POST Endpoint to create a new task
class TaskCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    """
    TaskCreateView POST Endpoint to create a new task
    """
    def post(self, request):
        try:
            serializer = TaskSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(user=request.user)
                return Response({"data": serializer.data}, status=status.HTTP_201_CREATED)
            return Response({"status": "error", "errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            import sys
            exc_type, exc_obj, exc_tb = sys.exc_info()
            print(f"Error in TaskCreateView: Line {exc_tb.tb_lineno}, Error: {e}")
            return Response({'status': 'error', 'message': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# PUT Endpoint to update an existing task by its ID
class TaskUpdateView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    """
    TaskUpdateView PUT Endpoint to update an existing task by its ID
    """
    def put(self, request, id):
        try:
            task = TaskModel.objects.get(pk=id, user=request.user)
            serializer = TaskSerializer(task, data=request.data)
            if serializer.is_valid():
                serializer.save()  
                return Response({"data": serializer.data}, status=status.HTTP_200_OK)
            else:
                return Response({"status": "error", "errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        except TaskModel.DoesNotExist:
            return Response({'status': 'error', 'message': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            import sys
            exc_type, exc_obj, exc_tb = sys.exc_info()
            print(f"Error in TaskUpdateView at line {exc_tb.tb_lineno}, Error: {e}")
            return Response({'status': 'error', 'message': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# DELETE Endpoint to delete a specific task by ID
class TaskDeleteView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    """
    TaskDeleteView DELETE Endpoint to delete a specific task by ID
    """
    def delete(self, request, id):
        try:
            task = TaskModel.objects.get(pk=id, user=request.user)
            task.delete()
            return Response({"message": "Task deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except TaskModel.DoesNotExist:
            return Response({'status': 'error', 'message': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            import sys
            exc_type, exc_obj, exc_tb = sys.exc_info()
            print(f"Error in TaskDeleteView: Line {exc_tb.tb_lineno}, Error: {e}")
            return Response({'status': 'error', 'message': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# API view to handle user registration
class RegisterView(APIView):
    permission_classes = [permissions.AllowAny] 
    """
    RegisterView API view to handle user registration
    """

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)