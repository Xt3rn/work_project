from django.db import models


class Diplom(models.Model):
<<<<<<< HEAD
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
    
  
=======
    org_name = models.CharField(verbose_name="Название образовательной организации",
                                help_text="Введите навзвание образовательной организации",
                                max_length=200, default="Введите данные")
    qualification = models.CharField(max_length=100,   
                                    verbose_name="Квалификация",
                                    help_text="Напишите квалификацию",
                                    default="Введите данные")
    ser_number = models.CharField(max_length=100,
                                    verbose_name="Номер серии",
                                    help_text="Введите номер серии",
                                    default="Введите данные")
    reg_number = models.CharField(max_length=10,
                                verbose_name="Регистрационный номер",
                                help_text="Введите регистрационный номер",
                                default="Введите данные")
    grant_date = models.DateField("Дата выдачи", default="Введите данные")
    student_name = models.CharField(max_length=200,
                                    verbose_name="ФИО",
                                    help_text="ФИО",
                                    default="Введите данные")
    speciality = models.CharField(max_length=100,
                                verbose_name="Специальность",
                                help_text="Введите специальность",
                                default="Введите данные")
    supervisor = models.CharField(max_length=200,
                                verbose_name="Руководитель",
                                help_text="Введите ФИО руководителя",
                                default="Введите данные")
    chairman = models.CharField(max_length=200,
                                verbose_name="Руководитель",
                                help_text="Введите ФИО руководителя",
                                default="Введите данные")
    year = models.DateField(verbose_name="Дата решения",
                            help_text="Введите дату решения",
                            default="Введите данные")
    copy = models.FileField(verbose_name="Копия диплома",
                            help_text="Вставьте копию диплома",
                            default="Введите данные")

>>>>>>> 0963acb87e05423018974b92a5d23be78db78a4b
    class Meta:
        ordering = ('add_date',)
        verbose_name = 'Документ'
        verbose_name_plural = 'Документы'

    def __str__(self):
<<<<<<< HEAD
        return f"{self.name} - ({self.add_date})"
=======
        return f"{self.student_name} - ({self.year})"
>>>>>>> 0963acb87e05423018974b92a5d23be78db78a4b
