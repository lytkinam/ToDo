from django.test import TestCase
from rest_framework.test import APIClient
from toDoRest.models import ToDo, Project
from userRest.models import User
from django.utils import timezone

class ToDoViewSetTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(email='testuser@example.com', password='testpassword')
        self.project = Project.objects.create(title='Test Project', url_repo='http://test.com')
        self.project.users.add(self.user)
        self.todo = ToDo.objects.create(
            project=self.project,
            text='Test ToDo',
            date_create=timezone.now(),
            date_update=timezone.now(),
            user_create=self.user,
            is_active=True
        )
        self.client.force_authenticate(user=self.user)

    def test_soft_delete_todo(self):
        """
        Ensure that a DELETE request to a ToDo item sets is_active to False.
        """
        url = f'/api/todo/{self.todo.id}/'
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 200)

        # Refresh the object from the database
        self.todo.refresh_from_db()

        # Check that the object is still in the database and is_active is False
        self.assertFalse(self.todo.is_active)
        self.assertTrue(ToDo.objects.filter(id=self.todo.id).exists())