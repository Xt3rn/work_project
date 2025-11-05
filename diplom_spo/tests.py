from django.test import TestCase
from .models import Diplom

class DiplomModelTest(TestCase):

    def setUp(self):
        self.diplom = Diplom.objects.create(
            name='Тестовый медполис',
        )

    def test_diplom_str_method(self):
        self.assertEqual(str(self.diplom), 'Тестовый медполис')
    
    def test_create_diplom(self):
        diplom_count = Diplom.objects.count()
        self.assertEqual(diplom_count, 1)
        self.assertEqual(self.diplom.name, 'Тестовый медполис')
    
    def test_update_diplom(self):
        self.diplom.name = 'Обновленный медполис'
        self.diplom.save()
        self.diplom.refresh_from_db()
        self.assertEqual(self.diplom.name, 'Обновленный медполис')
    
    def test_delete_diplom(self):
        self.diplom.delete()
        self.assertEqual(Diplom.objects.count(), 0)
