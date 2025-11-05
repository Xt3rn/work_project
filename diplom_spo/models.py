from django.db import models


class Diplom(models.Model):
    reg_number = models.CharField(max_length=10,
                                  verbose_name="Персональный номер",
                                  help_text="Введите персональный номер",
                                  default='Введите данные')
    name = models.CharField(max_length=200,
                                    verbose_name="ФИО",
                                    help_text="ФИО",
                                    default='Введите данные')
    grant_date = models.DateField(verbose_name="Дата рождения",
                                  help_text='Введите дату рождения',
                                  )
    sex = models.CharField(max_length=10,
                            verbose_name="Пол",
                           help_text='Введите пол',)
    add_date = models.DateField(verbose_name="Дата добавления",
                                help_text='Введите дату добавления документа')
    year = models.DateField(verbose_name="Срок действия",
                            help_text='Введите срок действия')
    custom_id = models.AutoField(primary_key=True)
    
  
    class Meta:
        ordering = ('add_date',)
        verbose_name = 'Документ'
        verbose_name_plural = 'Документы'

    def __str__(self):
        return f"{self.name} - ({self.add_date})"
